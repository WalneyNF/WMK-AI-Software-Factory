import unittest
import base64
import io
from PIL import Image
from server import compare, decode_image

class VisionTests(unittest.TestCase):
    def test_identical(self):
        a=Image.new("RGB",(64,64),"white")
        self.assertEqual(compare(a,a)["pixels_alterados_pct"],0)
    def test_changed_quadrant(self):
        a=Image.new("RGB",(64,64),"white")
        b=a.copy()
        b.paste((0,0,0),(0,0,32,32))
        result=compare(a,b)
        self.assertEqual(result["pixels_alterados_pct"],25)
        self.assertEqual(len(result["regioes"]),16)
    def test_metadata(self):
        buf=io.BytesIO()
        Image.new("RGB",(10,20)).save(buf,format="PNG")
        _,m=decode_image(base64.b64encode(buf.getvalue()).decode())
        self.assertEqual(m["largura"],10)
        self.assertEqual(len(m["sha256"]),64)
    def test_bad_threshold(self):
        a=Image.new("RGB",(8,8))
        with self.assertRaises(ValueError):
            compare(a,a,0)

class FixtureTests(unittest.TestCase):
    def test_seven_pairs(self):
        from gerar_exemplos import THEMES, scene
        self.assertEqual(len(THEMES),7)
        for i in range(7):
            with self.subTest(pair=i):
                a,b=scene(i,False),scene(i,True)
                self.assertEqual(a.size,b.size)
                self.assertGreater(compare(a,b)["pixels_alterados_pct"],0)
                self.assertEqual(compare(a,a)["pixels_alterados_pct"],0)

if __name__=="__main__":
    unittest.main()
