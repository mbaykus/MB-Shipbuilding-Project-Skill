import tempfile
import unittest
from pathlib import Path
from tools.create_project import folders
from tools.build_universal import build


class Filing(unittest.TestCase):
    def test_folder_preview_and_boundaries(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folders(root)
            self.assertEqual(list(root.iterdir()), [])
            path = '02-Engineering/General-Arrangement'
            folders(root, [path], True)
            self.assertEqual(folders(root, [path], True)[root/path], 'existing')
            for bad in ['../x', '/tmp', 'bad']:
                with self.assertRaises(ValueError):
                    folders(root, ['90-Inbox', bad], True)
            self.assertFalse((root/'90-Inbox').exists())
            (root/'90-Inbox').symlink_to(root)
            with self.assertRaises(ValueError):
                folders(root, apply=True)

    def test_portable_routes(self):
        text = build()
        for name in ('folders', 'organize', 'find', 'check', 'apply'):
            self.assertIn('`mb docs ' + name + '`', text)
        self.assertIn('=== templates/project-structure/FOLDER-STRUCTURE.md ===', text)

    def test_duplicates(self):
        from tools.document_control import duplicates, scan
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d/'old').mkdir()
            for name, data in [('old/a','1'), ('a','2'), ('b','2')]:
                (d/name).write_text(data)
            (d/'link').symlink_to(d/'a')
            result = duplicates(dict(scan(d)))
            self.assertEqual(result['identical'], [['a','b']])
            self.assertEqual(result['name_conflicts'], [['a','old/a']])
            self.assertEqual(result['skipped_links_or_special'], ['link'])

    def test_register(self):
        import zipfile
        import xml.etree.ElementTree as ET
        from tools.build_universal import ROOT
        with zipfile.ZipFile(ROOT/'templates/project-structure/Master-Document-Register.xlsx') as z:
            book = ET.fromstring(z.read('xl/workbook.xml'))
            self.assertEqual([s.get('name') for s in book.findall('.//{*}sheet')],
                             ['Overview','Register','File History','Transmittals','Requirements','Relationships','Checks','Example'])
            self.assertEqual(len(ET.fromstring(z.read('xl/worksheets/sheet1.xml')).findall('.//{*}f')), 6)
            self.assertEqual(len(ET.fromstring(z.read('xl/tables/table1.xml')).findall('.//{*}tableColumn')), 29)

    def test_mdr_links_and_required(self):
        from tools.document_control import index, related, read_rows, requirements
        from tools.build_universal import ROOT
        book = ROOT/'templates/project-structure/Master-Document-Register.xlsx'
        self.assertFalse(read_rows(book, 'Register'))
        rows = read_rows(book, 'Example')
        ids = index(rows, 'NB-DEMO')
        self.assertEqual(ids['MDR-002']['C'],'R04')
        with self.assertRaises(ValueError):
            index(rows, 'NB-OTHER')
        req = [{'A':'S1','F':'MDR-002','G':'Complete','I':'REL-04'},
               {'A':'S2','G':'Not due'}, {'A':'S3','G':'Complete'}]
        self.assertEqual(requirements(req,ids),{'Complete':['S1'],'Not due':['S2'],'Verify':['S3']})
        self.assertEqual(len(related([{'B':'MDR-002','D':'S1'}],'S1')),1)

    def test_release(self):
        from tools.document_control import release_review
        records={'A':dict(A='GA', C='04', D='AFC', E='Yes', U='123', V='Yard', W='REF'),
                 'B':dict(A='GA', C='05', D='For Approval', E='No')}
        self.assertEqual(release_review(records,'GA','03')['review'],'Revision mismatch')
        records['B']['E']='Yes'
        self.assertEqual(release_review(records,'GA')['review'],'Verify release')

    def test_open_actions(self):
        from tools.document_control import outstanding
        rows=[dict(A='TR1',G='45292',H='45292',I='QA',J='Open'),dict(J='Closed'),dict(I='QA')]
        result=outstanding(rows,'2024-01-02','QA')
        self.assertEqual([r['timing'] for r in result],['Overdue','Verify due date'])
        self.assertTrue(result[0]['replied'])

    def test_search(self):
        from tools.document_control import search
        rows={'r1':dict(B='Dümen makinesi',C='R04'), 'r2':dict(B='Dümen',C='R040')}
        self.assertEqual(search(rows,'dumen R04'), ['r1'])
        with self.assertRaises(ValueError):
            search(rows,' ')

    def test_photos(self):
        from tools.document_control import photo_pairs
        rows=[dict(B='M1',C='Before',D='NCR-1'),dict(B='M2',C='After',D='NCR-2')]
        self.assertEqual(photo_pairs(rows,'NCR-1'),{'Before':['M1'],'After':[]})

    def test_delivery(self):
        from tools.delivery_package import preview, stage, local
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp).resolve()
            (root/'Plans').mkdir()
            book=root/'sample'
            book.write_text('template')
            src=root/'Plans/a.pdf'
            src.write_bytes(b'demo')
            row=dict(A='GA',C='04',D='As-Built',E='Yes',F='a.pdf',G='Plans/',L='M1',M='H',U='1',V='QA',W='rel')
            req=dict(A='R1',F='M1',G='Complete',I='ok')
            from tools.document_control import digest
            sheets={'Register':[row], 'Requirements':[req],
                    'File History':[dict(B='M1',J='Verified',H=digest(src))]}
            with patch('tools.delivery_package.read_rows',side_effect=lambda b,k:sheets[k]):
                plan=preview(root,book,'H',{'M1':'01-As-Built-Drawings'})
                stage(root,book,plan,root/'new')
                self.assertEqual((root/'new/01-As-Built-Drawings/a.pdf').read_bytes(),src.read_bytes())
                self.assertTrue((root/'new/00-Document-Index/Index.json').exists())
                with self.assertRaises(ValueError):
                    stage(root,book,plan,root/'new')
                src.write_bytes(b'changed')
                with self.assertRaises(ValueError):
                    stage(root,book,plan,root/'stale')
                with self.assertRaises(ValueError):
                    preview(root,book,'H',{'M1':'01-As-Built-Drawings'})
                self.assertFalse((root/'stale').exists())
                src.write_bytes(b'demo')
                row['D']='AFC'
                with self.assertRaises(ValueError):
                    preview(root,book,'H',{'M1':'01-As-Built-Drawings'})
                row['D']='As-Built'
                req['G']='Pending'
                with self.assertRaises(ValueError):
                    preview(root,book,'H',{'M1':'01-As-Built-Drawings'})
                with self.assertRaises(ValueError):
                    local(root,dict(F='out',G='../'))

    def test_integrity(self):
        from tools.document_control import audit, digest
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp).resolve()
            book=root/'mdr.xlsx'
            book.touch()
            (root/'GA').mkdir()
            old=root/'GA/old.pdf'
            old.write_bytes(b'original')
            check=digest(old)
            old.rename(root/'GA/new.pdf')
            (root/'GA/changed.pdf').write_bytes(b'edited')
            (root/'GA/z.docx').touch()
            rows=[dict(M='H',G='GA',F=k+'.pdf',L=k,X='unknown') for k in ('old','changed')]
            events=[dict(B=k,H=check,J='Verified') for k in ('old','changed')]
            with patch('tools.document_control.read_rows',side_effect=[rows,events]):
                report=audit(root,book,'H')
            self.assertEqual(report['possible_moves'],[['old','GA/new.pdf']])
            self.assertEqual(report['changed'],['changed'])
            self.assertEqual(report['empty'],['GA/z.docx'])
            self.assertIn('GA/z.docx',report['archive_error'])
            self.assertEqual(len(report['broken_previous_id']),2)

    def test_package_gates(self):
        from tools.document_control import digest, requirements
        from tools.delivery_package import preview
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp).resolve()
            book=root/'mdr.xlsx'
            book.touch()
            (root/'Plans').mkdir()
            src=root/'Plans/GA.pdf'
            src.write_text('signed')
            row=dict(A='GA',C='04',D='As-Built',E='Yes',F=src.name,G='Plans/',
                     L='M1',M='H',U='1',V='QA',W='REL-1')
            req=dict(A='R1',F='M1',G='Complete',I='Signed 1')
            event=dict(B='M1',J='Verified',H=digest(src))
            sheets={'Register':[row],'Requirements':[req],'File History':[event]}
            def plan():
                return preview(root,book,'H',{'M1':'01-As-Built-Drawings'})
            with patch('tools.delivery_package.read_rows',side_effect=lambda b,k:sheets[k]):
                for marker in ('Pending','Bekleniyor','-','TBD',''):
                    req['I']=marker
                    self.assertEqual(requirements([req],{'M1':row}),{'Verify':['R1']})
                    self.assertRaises(ValueError,plan)
                req['I']='Signed 1'
                sheets['Register'].append(dict(row,L='M2',C='05'))
                self.assertRaises(ValueError,plan)
                sheets['Register'][1]['E']='No'
                for history in ([],[dict(event,B='M2')],[event,dict(event,H='bad')],
                                [event,dict(event,H='0'*64)]):
                    sheets['File History']=history
                    self.assertRaises(ValueError,plan)
                sheets['File History']=[event]
                self.assertEqual(plan()['files'][0]['revision'],'04')
