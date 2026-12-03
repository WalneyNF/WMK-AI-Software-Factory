import tempfile, unittest
from pathlib import Path
from brain import Brain,train,step
class Tests(unittest.TestCase):
    def test_memory(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'m.db';b=Brain(p);b.teach('Engrenagem','Peça dentada')
            self.assertEqual(Brain(p).ask('O que é uma engrenagem?'),'Peça dentada')
            self.assertEqual(Brain(p).ask('O que é engrenagem?'),'Peça dentada')
            b.teach('Engrenagem','Nova descrição');self.assertEqual(b.ask('engrenagem'),'Nova descrição');b.forget('engrenagem');self.assertIsNone(b.ask('engrenagem'))
    def test_wall(self):self.assertEqual(step((0,1),0),((0,1),-2))
    def test_training(self):
        r=train(200);self.assertTrue(r['success']);self.assertEqual(r['path'][-1],(4,4));self.assertTrue(all(p not in r['walls'] for p in r['path']))
if __name__=='__main__':unittest.main()
