import unittest,json
from unittest.mock import patch,MagicMock
from research import search,source_url
class ResearchTests(unittest.TestCase):
    def test_url(self):
        self.assertTrue(source_url('https://pt.wikipedia.org/?curid=123'))
        self.assertFalse(source_url('https://pt.wikipedia.org.evil.test/?curid=123'))
    def test_search(self):
        response=MagicMock()
        response.__enter__.return_value.read.return_value=json.dumps({'query':{'pages':[{'title':'Python','pageid':7,'extract':'Linguagem','index':1}]}}).encode()
        with patch('research.urllib.request.urlopen',return_value=response):
            r=search('Python')
        self.assertEqual(r[0]['url'],'https://pt.wikipedia.org/?curid=7')
        self.assertEqual(r[0]['extract'],'Linguagem')
    def test_language(self):
        with self.assertRaises(ValueError):search('Python','bad')
