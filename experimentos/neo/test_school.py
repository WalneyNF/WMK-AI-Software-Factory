import unittest,tempfile
from pathlib import Path
from brain import Brain
from school import School,LESSONS,practice
class SchoolTests(unittest.TestCase):
    def test_study(self):
        with tempfile.TemporaryDirectory() as d:
            b=Brain(Path(d)/'m.db');s=School(b,Path(d)/'s.db')
            self.assertEqual(s.exam()['correct'],0)
            s.study([x[0] for x in LESSONS]);self.assertEqual(len(b.all()),len(LESSONS))
            self.assertGreater(s.exam()['correct'],0)
            self.assertEqual(s.classify('palavra de ativação')['lesson'],'wake')
    def test_practice(self):
        self.assertTrue(all(x['ok'] for x in practice()))
