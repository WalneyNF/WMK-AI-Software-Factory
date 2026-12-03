import unittest
from datasets import inspect,fit,parse,DEMO
class DatasetTests(unittest.TestCase):
    def test_demo(self):
        self.assertEqual(inspect(DEMO)['rows'],30)
    def test_linear(self):
        s='x,y\n'+'\n'.join(f'{i},{2*i+3}' for i in range(20))
        r=fit(s,'x','y');self.assertAlmostEqual(r['slope'],2);self.assertAlmostEqual(r['intercept'],3);self.assertAlmostEqual(r['mae'],0)
    def test_bad(self):
        with self.assertRaises(ValueError):parse('x,x\n1,2')
    def test_decimal(self):
        self.assertEqual(inspect('x;y\n1,5;2\n2,5;4')['stats'][0]['mean'],2)
