import unittest
from analise import audit, prediction, analyze
class Tests(unittest.TestCase):
    def test_audit(self):
        r=dict(season=2024,team="Exemplo",place=1,points=5,played=2,won=2,draw=0,loss=0,goals=3,goals_taken=1,goals_diff=2)
        self.assertEqual(audit([r])[0]["flags"],["pontos"])
        self.assertEqual(analyze([r])["titles"],{"Exemplo":1})
    def test_probability(self):
        p=prediction(1.6,1.1,30)
        self.assertAlmostEqual(p["win_a"]+p["draw"]+p["win_b"],1)
        self.assertGreater(p["win_a"],p["win_b"])
    def test_final(self):
        self.assertEqual(prediction(1,1,90,2,1)["win_a"],1)
if __name__=="__main__":unittest.main()
