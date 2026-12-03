import unittest
from engine import angle,inspect_pixels,production
class Tests(unittest.TestCase):
    def test_angle(self):self.assertAlmostEqual(angle([0,0],[1,0],[1,1]),90)
    def test_pixels(self):
        rgb=bytes([230,30,30]*25+[0,0,0]*25)
        self.assertEqual(inspect_pixels(5,10,rgb)[0]["bbox"],[0,0,5,5])
    def test_production(self):self.assertEqual(production(10,2,60)["qualidade_pct"],80)
if __name__=="__main__":unittest.main()
