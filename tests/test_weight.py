import unittest
from unittest.mock import patch
from pathlib import Path
from tools.weight import read,calculate
from tools.build_universal import ROOT


class Weight(unittest.TestCase):
    def setUp(self):
        self.data=read(ROOT/'templates/planning/Weight-Example.json')
        self.rows=self.data['changes']

    def test_mass_neutral(self):
        out=calculate(self.data)
        self.assertEqual(out['delta_t'],0)
        self.assertEqual(out['shift_m'],[.05,.01,.02])
        self.assertIn('review',out['stability_status'])

    def test_add(self):
        self.data['changes']=self.rows[1:2]
        out=calculate(self.data)
        self.assertEqual(out['final_t'],1005)
        self.assertAlmostEqual(out['final_m'][1],-5/1005,places=6)

    def test_separation(self):
        for key,value in [('units','kg,m'),('datum','FP'),('hull','X'),('date','2028-03-02'),
                          ('mass',-5),('mass',1001),('mass',True),('mass',float('nan')),
                          ('from',[1,2]),('evidence','TBD'),('operation','add')]:
            with self.subTest(key=key),self.assertRaises(ValueError):
                calculate(dict(self.data,changes=[dict(self.rows[0],**{key:value})]))

    def test_duplicate(self):
        self.rows.append(self.rows[0])
        with self.assertRaises(ValueError):
            calculate(self.data)

    def test_stability_missing(self):
        del self.data['stability']
        self.assertEqual(len(calculate(self.data)['warnings']),3)

    @patch('tools.weight.charter')
    @patch('tools.weight.register')
    def test_link(self,register,charter):
        self.data['changes']=self.rows[:1]
        register.side_effect=lambda root,num: [{'ID':'DWG-0001','Rev':'B'}] if num==2 else []
        result=calculate(self.data,Path('demo'))
        charter.assert_called_once_with(Path('demo'),'NB-DEMO')
        self.assertTrue(result['warnings'])
        self.rows[0]['rev']='C'
        with self.assertRaises(ValueError):
            calculate(self.data,Path('demo'))
