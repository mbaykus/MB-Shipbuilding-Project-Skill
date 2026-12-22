"""Build fictional private registers in a fresh directory and run two reviews."""
import argparse
from datetime import date
import json
from pathlib import Path
from tempfile import TemporaryDirectory

if __package__:
    from .completion import review
else:
    from completion import review

ROWS = {
    5:[('WLD-0001',{'Report and result':'Demo pass'})],
    6:[('SYS-0001',{'Installation check':'Pass','Test pack':'TP1','Reinstatement':'Recorded'})],
    7:[('COT-0001',{'Spec and result':'Pending','Status':'Open','Owner':'Coating / Boya',
                    'Next action':'Check repair / Tamiri incele'})],
    9:[('ITP-0001',{'Space ID':'TK-01','Space type':'Tank','Permit state':'Pending',
                    'Plan rev and step':'A 1','Result':'Pending','Status':'Open',
                    'Related IDs':'WLD-0001, COT-0001'}),
       ('ITP-0002',{'Plan rev and step':'B 2','Point type':'Hold','Release ref':'R2','Result':'Pass'})],
    10:[('TR-0001',{'Stage':'MC','Related IDs':'SYS-0001, ITP-0002'}),
        ('TR-0002',{'Stage':'COM','Prerequisite IDs':'TR-0001','Measured':'5 bar','Target and units':'5 bar'}),
        ('TR-0003',{'Stage':'HO','Prerequisite IDs':'TR-0002','Receiving party':'Demo yard',
                    'Dossier ref':'D1','Signed ref':'TBD','Status':'Pending review'})],
    11:[('NCR-0001',{'Status':'Open','Related IDs':'COT-0001','Location':'TK-01',
                     'Owner':'QC','Next action':'Reinspect / Tekrar incele'})]
}


def create(folder):
    folder.mkdir()
    for src in (Path(__file__).resolve().parents[1]/'templates/nb-tracker').glob('*.md'):
        number=int(src.name[:2])
        text=src.read_text(encoding='utf8').replace('| Hull ID and yard |  |  |','| Hull ID and yard | NB-DEMO | DEMO |')
        lines=text.splitlines()
        if number in ROWS:
            i=next(i for i,line in enumerate(lines) if line.startswith('| ID |'))
            fields=[v.strip() for v in lines[i].strip('|').split('|')]
            rows=[]
            for key,values in ROWS[number]:
                row={'ID':key,'Updated':'2028-03-01','Evidence':'DEMO '+key,'Status':'Closed'}
                if number==10:
                    row.update({'Procedure rev':'A','Witness and verdict':'Demo pass','Package ID':'SW-01',
                                'Signed ref':'Demo '+key,'Stage date':'2028-03-01'})
                row.update(values)
                rows.append('| '+' | '.join(row.get(k,'') for k in fields)+' |')
            lines[i+2:i+3]=rows
        (folder/src.name).write_text('# DEMO · Fictional / Kurgusal\n\n'+'\n'.join(lines)+'\n',encoding='utf8')
    return [review(folder,'NB-DEMO',date(2028,3,2),mode,[scope])
            for mode,scope in [('spaces','TK-01'),('handover','SW-01')]]


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--save',type=Path)
    args=parser.parse_args()
    try:
        with TemporaryDirectory() as tmp:
            print(json.dumps(create(args.save or Path(tmp)/'NB-DEMO'),ensure_ascii=False,indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
