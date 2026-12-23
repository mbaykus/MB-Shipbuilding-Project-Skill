from pathlib import Path
import json
import tempfile
import unittest
from zipfile import ZipFile
from xml.sax.saxutils import escape

from tools import demo
from tools.build_universal import ROOT
from test_orders import run_readonly, fill


def xlsx(path, rows, epoch=False, extra=False):
    with ZipFile(path,'w') as z:
        z.writestr('xl/workbook.xml', f'<workbook xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><workbookPr date1904="{int(epoch)}"/><sheets><sheet name="Steel" r:id="s"/></sheets></workbook>')
        z.writestr('xl/_rels/workbook.xml.rels','<Relationships><Relationship Id="s" Type="test/worksheet" Target="worksheets/s.xml"/></Relationships>')
        content=''
        for i,values in enumerate(rows,1):
            content+=f'<row r="{i}">'
            for col,value in zip('ABCDEFGH',values):
                kind,body = value if isinstance(value,tuple) else ('str',f'<v>{escape(str(value))}</v>')
                content+=f'<c r="{col}{i}" t="{kind}">{body}</c>'
            content+='</row>'
        z.writestr('xl/worksheets/s.xml','<worksheet><sheetData>'+content+'</sheetData></worksheet>')
        if extra:
            z.writestr('xl/vbaProject.bin','')
    return path


def catalog(root, sources, maps):
    doc=(ROOT/'templates/intake/DATA-SOURCES.md').read_text(encoding='utf-8')
    for width,rows in [(2,[['NB-DEMO','2027-01-06']]),(9,sources),(7,maps)]:
        blank='|'+'  |'*width
        doc=doc.replace('\n'+blank+'\n','\n'+'\n'.join('| '+' | '.join(map(str,r))+' |' for r in rows)+'\n',1)
    (root/'DATA-SOURCES.md').write_text(doc,encoding='utf8')


class Sources(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)/'NB-DEMO'
        demo.create(self.root)
        self.sources=[['S1','Steel','','QC',7,'2026-12-28','','Yes','BLOCK-PROGRESS']]
        self.maps=[['S1','Steel',1,'Code','Block','','none']]+[
            ['S1','Steel',1,c,'Reported %',f'ST-0{i}','x100'] for i,c in enumerate('BCD',1)]
        self.rows=[['Code','Cut','Build','Join','Note'],['B01',1,0.5,0,''],['B02',0.4,0,0,'']]
        self.file=self.root/'demo.xlsx'

    def read(self,*args,fail=False):
        catalog(self.root,self.sources,self.maps)
        proc=run_readonly(self.root,'data_sources.py',self.root,*args,'--json')
        if fail:
            self.assertNotEqual(proc.returncode,0)
            return proc.stderr
        self.assertEqual(proc.returncode,0,proc.stderr)
        return json.loads(proc.stdout)

    def preview(self,**opts):
        return self.read('--preview','s1',xlsx(self.file,self.rows,**opts))

    def test_wide(self):
        out=self.preview()
        rows=out['tables']['Progress']
        self.assertEqual([float(r['Reported %']) for r in rows],[100,50,0,40,0,0])
        self.assertTrue(all(r['Accepted %']=='' for r in rows))
        self.assertIn('Note',str(out['issues']))
        self.assertIn('Taslak, kaydedilmedi',out['markdown'])
        self.maps[1][-1]='none'
        out=self.preview()
        self.assertIn('oran olabilir',str(out))
        self.assertEqual(out['tables']['Progress'][3]['Reported %'],'0.4')

    def test_dates(self):
        self.maps=self.maps[:1]+[['S1','Steel',1,'B','Updated','ST-01','date']]
        self.rows[1][1]=1
        self.rows[2][1]=60
        self.assertIn('1904-01-02',str(self.preview(epoch=True)))
        self.assertIn('1900-01-01',str(self.preview()))
        self.assertIn('YYYY-MM-DD',str(self.preview()['issues']))

    def test_formulas(self):
        self.rows[1][1:4]=[('n','<f>1</f><v>1</v>'),('n','<f>1</f>'),('e','<v>#REF!</v>')]
        out=self.preview()
        self.assertIn('formül sonucu',str(out))
        self.assertIn('C2',str(out['issues']))
        self.assertIn('D2',str(out['issues']))
        self.assertEqual([r['Reported %'] for r in out['tables']['Progress'][:3]],['100','',''])

    def test_missing_and_duplicate(self):
        self.maps[1][3]='No such heading'
        self.rows.append([])
        out=self.preview()
        self.assertIn('No such heading',str(out['issues']))
        self.assertIn('4',str(out['issues']))
        self.maps[0][1]='Absent'
        self.assertIn('Absent',str(self.preview()['issues']))
        self.maps[0][1]='Steel'
        self.rows.append(['b01'])
        self.assertIn('b01',self.read('--preview','S1',xlsx(self.file,self.rows),fail=True).lower())

    def test_age(self):
        for value,word in [('2026-12-28','eski veri'),('2026-12-30','güncel'),('2027-01-07','gelecek'),
                           ('TBD','bilinmiyor'),('','bilinmiyor'),('bad','bilinmiyor')]:
            self.sources[0][5]=value
            self.assertIn(word,str(self.read()['sources']))
        self.sources.append(['s1',*self.sources[0][1:]])
        self.read(fail=True)

    def test_compare(self):
        self.sources.append(['S2',*self.sources[0][1:7],'No','BLOCK-PROGRESS'])
        self.maps=self.maps[:1]+[['S1','Steel',1,'B','Tonnes (t)','','none']]
        self.maps += [['S2',*r[1:]] for r in self.maps]
        a=xlsx(self.file,[self.rows[0],['B01',100]])
        b=xlsx(self.root/'second.xlsx',[self.rows[0],['B01',105]])
        out=self.read('--preview','S1',a,'--preview','S2',b)
        self.assertEqual(len(out['conflicts']),1)
        for value in ['S1','S2','100','105','Yes','No']:
            self.assertIn(value,str(out['conflicts']))

    def test_register(self):
        for target,field in [('04','Lead days'),('00','Impact')]:
            fill(self.root,int(target),[{'ID':'A1',field:'3','Updated':'2027-01-05'}])
            self.sources[0][-1]=target
            self.maps=[['S1','Steel',1,'Code','ID','','none'],['S1','Steel',1,'Cut',field,'','none']]
            self.rows=[self.rows[0],['A1',4]]
            out=self.preview()
            self.assertEqual(len(out['conflicts']),1)
            self.assertIn('2027-01-05',str(out['conflicts']))

    def test_rejections(self):
        self.file.write_text('bad',encoding='utf-8')
        self.read('--preview','S1',self.file,fail=True)
        link=self.root/'link.xlsx'
        link.symlink_to(xlsx(self.file,self.rows))
        self.read('--preview','S1',link,fail=True)
        self.read('--preview','S1',xlsx(self.file.with_suffix('.xlsm'),self.rows),fail=True)
        self.read('--preview','S1',xlsx(self.file,self.rows,extra=True),fail=True)

    def test_bad_numbers_and_reverse(self):
        self.rows[1][1:4]=['1E-2','1.234,5','50%']
        self.rows[2][1:4]=['TBD','','-']
        out=self.preview()
        self.assertTrue(all(not r['Reported %'] for r in out['tables']['Progress']))
        self.assertIn('plain number',str(out['issues']))
        self.maps=self.maps[:1]+[['S1','Steel',1,col,field,'ST-01','date']
                                for col,field in [('B','Baseline start'),('C','Baseline finish')]]
        self.rows[1][1:3]=['2027-01-06','2027-01-01']
        self.assertIn('before start',str(self.preview()['issues']))

    def test_target_block(self):
        self.maps=self.maps[:1]+[['S1','Steel',1,'Cut','Tonnes (t)','','none']]
        self.rows=self.rows[:2]
        template=(ROOT/'templates/production/BLOCK-PROGRESS.md').read_text(encoding='utf-8')
        path=self.root/'BLOCK-PROGRESS.md'
        path.write_text(template.replace('|  |  |  |  |  |','| NB-DEMO | 2027-01-01 |  |  |  |',1)
                         .replace('\n|  |  |  |  |\n','\n| B01 |  | 150 |  |\n',1),encoding='utf-8')
        self.assertIn('150',str(self.preview()['conflicts']))

    def test_total_and_unmapped_acceptance(self):
        self.rows.append(['Toplam',1,0.5,1])
        self.rows.append(['',2,3,4])
        out=self.preview()
        self.assertIn('Toplam',str(out['issues']))
        self.assertEqual(len(out['tables']['Progress']),6)
        self.assertTrue(all(not r['Accepted %'] for r in out['tables']['Progress']))

    def test_date_and_status_cli(self):
        self.preview()
        result=run_readonly(self.root,'data_sources.py',self.root,'--preview','S1',self.file)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertIn('Taslak, kaydedilmedi',result.stdout)
        self.assertIn('| Block | Stage | Reported % | Accepted % |',result.stdout)
        self.assertIn('eski veri',result.stdout)

    def two_sheets(self, second, field, mode):
        # Combine two synthetic sheets in a temporary NB-DEMO workbook.
        with ZipFile(xlsx(self.file,self.rows)) as first:
            parts={n:first.read(n) for n in first.namelist()}
        with ZipFile(xlsx(self.root/'plan.xlsx',second)) as other:
            parts['xl/worksheets/p.xml']=other.read('xl/worksheets/s.xml')
        for name,end,extra in [('xl/workbook.xml',b'</sheets>',b'<sheet name="Plan" r:id="p"/>'),
                               ('xl/_rels/workbook.xml.rels',b'</Relationships>',
                                b'<Relationship Id="p" Type="test/worksheet" Target="worksheets/p.xml"/>')]:
            parts[name]=parts[name].replace(end,extra+end)
        with ZipFile(self.file,'w') as archive:
            for name,content in parts.items():
                archive.writestr(name,content)
        self.maps.extend([['S1','Plan',1,'Code','Block','','none'],
                          ['S1','Plan',1,'B',field,'ST-01',mode]])
        return self.read('--preview','S1',self.file)

    def test_merge_sheets(self):
        result=self.two_sheets([['Code','Start'],['b01','2027-01-01']],'Baseline start','date')
        rows=result['tables']['Progress']
        self.assertEqual(len(rows),6)
        self.assertEqual((rows[0]['Block'],rows[0]['Reported %'],rows[0]['Baseline start']),
                         ('B01','100','2027-01-01'))

    def test_sheet_conflict(self):
        result=self.two_sheets([['Code','Cut'],['B02',51]],'Reported %','none')
        self.assertEqual(result['tables']['Progress'][3]['Reported %'],'')
        self.assertEqual(len(result['conflicts']),1)
        for token in ('Steel','Plan','40','51'):
            self.assertIn(token,str(result['conflicts']))

    def test_same_sheet_duplicate(self):
        self.rows.append(['b02',0.5])
        error=self.read('--preview','S1',xlsx(self.file,self.rows),fail=True)
        self.assertIn('duplicate ID',error)

    def test_letter_blank_header(self):
        self.rows[0][1]=''
        data=self.preview()
        self.assertEqual(str(data['issues']).count('başlık boş, harfle eşlendi'),1)
        self.assertEqual(data['tables']['Progress'][0]['Reported %'],'100')
        self.rows[0][1]='Cut'
        self.assertNotIn('başlık boş',str(self.preview()['issues']))
        self.rows[0][4]='B'
        self.rows[1][4]='0.6'
        self.assertEqual(self.preview()['tables']['Progress'][0]['Reported %'],'60')

    def test_empty_column(self):
        self.rows[1][1]=self.rows[2][1]=''
        self.assertIn('Steel!B ·',str(self.preview()['issues']))

    def test_formula_groups(self):
        formula=('n','<f>1</f><v>0.5</v>')
        self.maps=self.maps[:1]+[['S1','Steel',1,c,'Reported %',f'ST-{c}','x100'] for c in 'BCDEFGH']
        self.rows=[['Code',*list('BCDEFGH')]]+[[f'B{i:03}',*([formula]*7)] for i in range(200)]
        grouped=self.preview()['issues']
        self.assertEqual(len(grouped),7)
        for col in 'BCDEFGH':
            self.assertIn(f'Steel!{col} · 200 hücre · formül sonucu',str(grouped))
        self.rows[50][2]=('e','<v>#REF!</v>')
        self.rows[60][3]=('n','<f>1</f>')
        notes=self.preview()['issues']
        groups=[s for s in notes if 'dosyanın son' in s]
        self.assertEqual(len(groups),7)
        self.assertIn('Steel!B · 200 hücre · formül sonucu',str(groups))
        self.assertIn('Steel!C51',str(notes[:2]))
        self.assertIn('Steel!D61',str(notes[:2]))
        self.maps=self.maps[:2]
        notes=self.preview()['issues']
        self.assertEqual(sum('dosyanın son' in s for s in notes),1)

    def test_excel_numeric_precision(self):
        self.rows[1][1:4]=[('n','<v>0.28999999999999998</v>'),('n','<v>5.0000000000000001E-3</v>'),'1E3']
        data=self.preview()
        self.assertEqual([r['Reported %'] for r in data['tables']['Progress'][:3]],['29','0.5',''])
        self.assertIn('D2',str(data['issues']))
        self.maps=self.maps[:1]+[['S1','Steel',1,'B','Tonnes (t)','','none']]
        self.rows[1][1]='1.200'
        self.assertIn('Ondalık ayırıcı',str(self.preview()['issues']))

    def test_numeric_conflict(self):
        self.maps=self.maps[:1]+[['S1','Steel',1,'B','Tonnes (t)','','none']]
        self.sources.append(['S2',*self.sources[0][1:]])
        self.maps += [['S2',*r[1:]] for r in self.maps]
        a=xlsx(self.file,[self.rows[0],['B01','50']])
        for raw,expected in [('50.0',0),('51',1)]:
            b=xlsx(self.root/'other.xlsx',[self.rows[0],['B01',raw]])
            self.assertEqual(len(self.read('--preview','S1',a,'--preview','S2',b)['conflicts']),expected)

    def test_subtotal_counts(self):
        self.rows.extend([[v,1] for v in ['7 blok','7 blok','1 blok','1 block','8 BLOCKS']])
        data=self.preview()
        self.assertEqual(len(data['tables']['Progress']),6)
        self.assertEqual(sum('Toplam' in s for s in data['issues']),5)
        self.rows.append(['b01',1])
        self.assertIn('duplicate ID',self.read('--preview','S1',xlsx(self.file,self.rows),fail=True))

    def test_numeric_mass(self):
        self.maps=self.maps[:1]+[['S1','Steel',1,'B','Tonnes (t)','','none']]
        self.rows=[['Code','t'],['B01',('n','<v>32.178</v>')],['B02','1.200'],['B03',('n','<v>100</v>')]]
        data=self.preview()
        self.assertEqual([r['Tonnes (t)'] for r in data['tables']['Blocks']],['32.1780','1.200','100'])
        self.assertEqual(sum('Ondalık ayırıcı' in s for s in data['issues']),1)

    def test_sheet_noise(self):
        self.maps=self.maps[:1]+[['S1','Steel',1,'B','Baseline start','ST-01','date']]
        zero=('n','<f>0</f><v>0</v>')
        self.rows=[['Code','Date','Extra','Note',''],['B01',zero],['B02',zero],['B03','bad'],[],[]]
        data=self.preview()
        notes=data['issues']
        self.assertIn('Steel!B4',notes[0])
        self.assertEqual(sum('Eşlenmedi' in n for n in notes),1)
        self.assertEqual(sum('Kimlik boş' in n for n in notes),1)
        self.assertNotIn('Steel!E',str(notes))
        self.assertIn('Steel!B · 2',str(notes))
        self.assertIn('B3',str(data['issue_details']))
        self.assertFalse(data['tables']['Progress'][0]['Baseline start'])

    def test_conflict_addresses(self):
        data=self.two_sheets([['Code','Cut'],['B02',51]],'Reported %','none')
        self.assertIn('Steel!B3',str(data['conflicts']))
        self.assertIn('Plan!B2',str(data['conflicts']))

    def test_zero_date_without_transform(self):
        self.maps=self.maps[:1]+[['S1','Steel',1,'B','Updated','ST-01','none']]
        self.rows=[['Code','Date'],['B01',('n','<v>0</v>')],['B02','0']]
        data=self.preview()
        self.assertEqual([r['Updated'] for r in data['tables']['Progress']],['','0'])
        self.assertIn('Steel!B2',str(data['issue_details']))
