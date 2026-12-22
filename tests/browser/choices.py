# Optional browser smoke test. Run from repository root with Playwright and Chromium.
from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium')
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
  for topic in ['weekly','milestones','settings','setup','docs','delivery','sister']:
   p.select_option('#topic',topic)
   assert p.locator('fieldset').count()==p.locator('fieldset textarea').count()>0
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),topic
  print(w,'preset checks passed')
  p.set_input_files('#file','templates/selection/Example-Questions.json')
  p.check('#q1-1')
  p.check('#q2-0')
  p.check('#q2-1')
  assert 'Port, Starboard' in p.locator('#result').input_value()
  p.uncheck('#q1-1')
  assert 'Starboard' not in p.locator('#result').input_value()
 browser.close()
