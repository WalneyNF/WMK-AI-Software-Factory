import unittest
from server import reply
class TestRules(unittest.TestCase):
    def test_greeting(self):self.assertIn('Genesis',reply('Olá!',{'name':'Genesis'}))
    def test_preferences(self):self.assertIn('futebol',reply('Quais meus gostos?',{'likes':'futebol'}))
    def test_unknown(self):self.assertIsNone(reply('Explique geometria',{}))
if __name__=='__main__':unittest.main()
