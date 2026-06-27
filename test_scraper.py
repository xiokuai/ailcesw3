import unittest
from unittest.mock import patch, MagicMock
from scraper_api import AliceScraper

class TestAliceScraper(unittest.TestCase):
    def setUp(self):
        self.scraper = AliceScraper()

    @patch('cloudscraper.CloudScraper.get')
    def test_get_category_list(self, mock_get):
        mock_response = MagicMock()
        mock_response.text = '''
        <html><body>
            <a href="/novel/123.html">Novel 1</a>
            <a href="/novel/456.html">Novel 2</a>
            <a href="/novel/123.html">Novel 1 Duplicate</a>
        </body></html>
        '''
        mock_get.return_value = mock_response

        results = self.scraper.get_category_list()
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]['url'], '/novel/123.html')
        self.assertEqual(results[0]['title'], 'Novel 1')
        self.assertEqual(results[1]['url'], '/novel/456.html')
        self.assertEqual(results[1]['title'], 'Novel 2')

    @patch('cloudscraper.CloudScraper.get')
    def test_search_novels(self, mock_get):
        mock_response = MagicMock()
        mock_response.text = '''
        <html><body>
            <a href="/novel/789.html">1. Novel Search 1</a>
            <a href="/novel/101.html">2. Novel Search 2</a>
            <a href="/novel/789.html">1. Novel Search 1 Duplicate</a>
        </body></html>
        '''
        mock_get.return_value = mock_response

        results = self.scraper.search_novels("keyword")
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]['url'], '/novel/789.html')
        self.assertEqual(results[0]['title'], 'Novel Search 1')
        self.assertEqual(results[1]['url'], '/novel/101.html')
        self.assertEqual(results[1]['title'], 'Novel Search 2')

    @patch('cloudscraper.CloudScraper.get')
    def test_get_novel_chapters(self, mock_get):
        mock_response = MagicMock()
        mock_response.text = '''
        <html><body>
            <a href="/book/123/abc.html">Chapter 1</a>
            <a href="/book/123/def.html">开始阅读</a>
            <a href="/book/123/bcd.html">Chapter 2</a>
            <a href="/book/123/abc.html">Chapter 1 Duplicate</a>
        </body></html>
        '''
        mock_get.return_value = mock_response

        results = self.scraper.get_novel_chapters("123")
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]['url'], '/book/123/abc.html')
        self.assertEqual(results[0]['title'], 'Chapter 1')
        self.assertEqual(results[1]['url'], '/book/123/bcd.html')
        self.assertEqual(results[1]['title'], 'Chapter 2')

if __name__ == '__main__':
    unittest.main()
