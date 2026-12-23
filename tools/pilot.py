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
