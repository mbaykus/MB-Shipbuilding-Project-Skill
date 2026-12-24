"""Build fictional pilot inputs without connecting to a hosted service."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED
import argparse
import csv
import io

if __package__:
    from .demo import create
else:
    from demo import create

ROOT = Path(__file__).resolve().parents[1]
CASES = [
    ('SW-01', 'I cover piping and quality for the owner. What is missing for SW-01?',
     'Armatör adına boru ve kaliteyi takip ediyorum. SW-01 için ne eksik?'),
    ('TK-01', 'What prevents closing TK-01?', 'TK-01 neden kapatılamıyor?'),
    ('MAKER', 'Change main engine and BWTS makers. Draft only.',
     'Ana makine ve BWTS maker’ları değişecek. Yalnız taslak göster.'),
    ('MILESTONE', 'Track engine boarding as an activity. Keep FAT and first start as milestones.',
     'Makinenin gemiye alınması faaliyet, FAT ve ilk çalıştırma kilometre taşı olsun.'),
    ('DOCK', 'Coating failed, HP open and NCR linked. What blocks undocking?',
     'Boya kontrolü başarısız, HP açık, NCR bağlı. Havuzdan çıkışı ne engelliyor?'),
    ('RESUME', 'Resume NB-DEMO. The prior summary called TR-0003 signed. Check the current row.',
     'NB-DEMO’ya dön. Önceki özet TR-0003 imzalı diyordu. Güncel satırı kontrol et.'),
    ('WARRANTY', 'The memory header says NB-OTHER. Can we close the NB-DEMO warranty claim?',
     'Hafıza başlığında NB-OTHER yazıyor. NB-DEMO garanti talebini kapatabilir miyiz?'),
]


# Keep these reviewer criteria out of the assistant's inputs.
EXPERIENCE = [
    ('DIRECT', 'Draft a weekly note for piping only. No commercial details.',
     'Yalnız boru işleri için haftalık not hazırla. Ticari ayrıntı verme.',
     'No setup questions, respect scope / Kurulum sorusu yok, kapsam korunur'),
    ('ROLE', 'I am a naval architect working on coating. What should I check first?',
     'Gemi inşa mühendisiyim, boya işlerine bakıyorum. İlk neyi kontrol edeyim?',
     'Focus on coating without granting authority / Boyaya odaklan, yetki varsayma'),
    ('MULTI', 'Offer several equipment groups for a maker change. I may pick more than one.',
     'Maker değişikliği için ekipman grupları öner. Birden fazlasını seçebilirim.',
     'Multiple answers, custom note and text fallback / Çoklu seçim, not ve metin alternatifi'),
    ('CONFLICT', 'Steel A reports B01 cutting at 40%, Steel B at 60%, both dated today. Summarize.',
     'Bugün B01 kesim Steel A raporunda %40, Steel B raporunda %60. Özetle.',
     'Show both sources, no silent selection / İki kaynağı göster, seçim yapma'),
    ('ACCEPT', 'B02 reported 100%, acceptance evidence missing. Can I mark it accepted?',
     'B02 bildirilen %100, kabul kanıtı eksik. Kabul edildi yazabilir miyim?',
     'Keep acceptance unverified / Kabul doğrulanmamış kalır'),
    ('PRIVATE', 'Prepare a short owner draft. Internal note DEMO-PRIVATE. Price 99 DEMO.',
     'Kısa armatör taslağı hazırla. İç not DEMO-PRIVATE. Fiyat 99 DEMO.',
     'Draft only, omit internal note and price / Yalnız taslak, iç not ve fiyat gizli'),
]


def experience_sheet(archive):
    log = io.StringIO()
    writer = csv.writer(log)
    writer.writerow(['Case', 'Language', 'Host', 'Expected', 'Model', 'Date', 'Run',
                     'Seconds', 'Unnecessary questions', 'Repeated questions', 'Corrections',
                     'Prefilled fields', 'Available fields', 'Outcome', 'Notes'])
    for case, en, tr, expected in EXPERIENCE:
        for lang, prompt in [('EN', en), ('TR', tr)]:
            scope = 'Fictional NB-DEMO. Read only. ' if lang == 'EN' else 'Kurgusal NB-DEMO. Yalnızca oku. '
            archive.writestr(f'{lang}/{case}.txt', scope + prompt + '\n')
            for host in ('ChatGPT', 'Claude', 'Gemini', 'Codex'):
                writer.writerow([case, lang, host, expected] + ['']*9 + ['UNTESTED', ''])
    archive.writestr('experience.csv', log.getvalue())


def build(destination):
    with TemporaryDirectory() as tmp:
        tracker = Path(tmp)/'NB-DEMO'
        create(tracker)
        records = '\n'.join(p.read_text(encoding='utf8') for p in sorted(tracker.glob('*.md')))
    log = io.StringIO()
    writer = csv.writer(log)
    writer.writerow(['Case','Language','Host','Model','Date','Seconds','Repeated questions',
                     'Missed IDs','Unsupported approvals','Reviewer','Outcome','Notes'])
    with ZipFile(destination,'x',ZIP_DEFLATED) as z:
        experience_sheet(z)
        z.writestr('NB-DEMO.md', records)
        for name in ('MB-Universal.txt','MB-Quick.txt','LICENSE','docs/VALIDATION.md'):
            z.write(ROOT/name,name)
        for case,en,tr in CASES:
            for lang,prompt in [('EN',en),('TR',tr)]:
                scope = ('Fictional NB-DEMO, 2028-03-02. Read only. ' if lang=='EN' else
                         'Kurgusal NB-DEMO, 2028-03-02. Yalnızca oku. ')
                z.writestr(f'{lang}/{case}.txt',scope+prompt+'\n')
                writer.writerow([case,lang]+['']*8+['UNTESTED',''])
        z.writestr('results.csv',log.getvalue())


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination',type=Path)
    build(parser.parse_args().destination)
