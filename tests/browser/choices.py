# Optional browser smoke test. Run from repository root with Playwright and Chromium.
from playwright.sync_api import sync_playwright
from pathlib import Path
import json, os
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ.get("MB_CHROMIUM") or (None if os.environ.get("CI") else "/usr/bin/chromium"))
 for w in (375,1280):
  p=browser.new_page(viewport={'width':w,'height':800})
  p.on("pageerror",lambda e:print(e))
  p.set_default_timeout(2500)
  p.set_content((Path.cwd()/'templates/selection/MB-Choices.html').read_text())
  assert not p.locator('#group-equipment').count()
  p.check('#maker-2')
  for i in [0,1,6]:p.check('#equipment-'+str(i))
  p.fill('#note-equipment','Test / farklı')
  assert p.locator('#group-equipment input:checked').count()==3
  p.click('#quick')
  with p.expect_download() as dx:p.click('#save')
  file=dx.value.path()
  data=json.loads(file.read_text())
  assert data['answers'][1]['picks']==[0,1,6]
  p.check('#maker-0')
  assert 'equipment' not in p.locator('#result').input_value() and 'BWTS' not in p.locator('#result').input_value()
  p.on('dialog',lambda dialog:dialog.accept())
  p.set_input_files('#file',file)
  p.wait_for_selector('#equipment-0')
  assert p.locator('#group-equipment input:checked').count()==3
  p.click('#lang')
  assert 'Main engine' in p.locator('#result').input_value()
  for topic in ['templates','wbs','schedule','progress','risks','weekly','milestones','settings','setup','docs','delivery','sister']:
   p.select_option('#topic',topic)
   assert p.locator('fieldset').count()==p.locator('fieldset textarea').count()>0
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),topic
  p.select_option('#topic','risks')
  assert not p.locator('#group-p').count()
  p.check('#scale-1')
  p.check('#p-3')
  p.check('#i-4')
  p.check('#riskTopics-0')
  p.check('#riskTopics-1')
  p.fill('#note-riskTopics','B12')
  assert 'B12' in p.locator('#result').input_value()
  p.check('#scale-0')
  assert not p.locator('#group-p').count()
  p.select_option('#topic','wbs')
  p.check('#teams-0')
  p.check('#teams-1')
  assert p.locator('#group-teams input:checked').count()==2
  p.select_option("#topic","schedule")
  p.check("#scenario-0")
  p.fill("#note-extend","WP-20")
  p.fill("#group-extend input","4")
  assert "WP-20" in p.locator("#result").input_value()
  p.check("#scenario-1")
  assert "WP-20" not in p.locator("#result").input_value()
  p.select_option("#topic","progress")
  p.check("#metrics-0")
  p.check("#metrics-2")
  assert p.locator("#group-metrics input:checked").count()==2
  print(w,'preset checks passed')
  p.set_input_files('#file','templates/selection/Example-Questions.json')
  p.check('#q1-1')
  p.check('#q2-0')
  p.check('#q2-1')
  assert 'Port, Starboard' in p.locator('#result').input_value()
  p.uncheck('#q1-1')
  assert 'Starboard' not in p.locator('#result').input_value()
  p.select_option('#topic','setup')
  p.check('#party-1')
  p.check('#roles-6')
  p.check('#roles-11')
  p.fill('#note-roles','Saha notu')
  p.click('#defer-roles')
  assert 'Deferred' in p.input_value('#result') and 'Saha notu' not in p.input_value('#result')
  with p.expect_download() as dl:p.click('#save')
  saved=dl.value.path()
  data=json.loads(saved.read_text())
  assert [a['id'] for a in data['answers']]==['party']
  assert data['drafts'][0]['picks']==[6,11]
  p.click('#clear')
  p.set_input_files('#file',saved)
  p.wait_for_selector('#roles-6:disabled')
  p.click('#defer-roles')
  assert p.input_value('#note-roles')=='Saha notu'
  assert p.locator('#group-roles input:checked').count()==2
  p.select_option('#topic','sister')
  p.check('#maker-2')
  p.check('#equipment-0')
  p.click('#defer-maker')
  assert 'Main engine' not in p.input_value('#result')
  p.click('#defer-maker')
  assert p.is_checked('#equipment-0')
 browser.close()
