import unittest
from unittest.mock import patch
from scraper_api import AliceScraper

class TestAliceScraperMock(unittest.TestCase):
    def setUp(self):
        self.scraper = AliceScraper()

    @patch('cloudscraper.CloudScraper.get')
    def test_get_category_list(self, mock_get):
        mock_get.return_value.text = '''
        <html>
            <body>
                <li class="two"><a href="/novel/12345.html">Novel Title 1</a></li>
                <li class="two"><a href="/novel/12345.html">Novel Title 1 (Duplicate)</a></li>
                <li class="two"><a href="/novel/67890.html">Novel Title 2</a></li>
            </body>
        </html>
        '''
        results = self.scraper.get_category_list('64')
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]['url'], '/novel/12345.html')
        self.assertEqual(results[0]['title'], 'Novel Title 1')
        self.assertEqual(results[1]['url'], '/novel/67890.html')
        self.assertEqual(results[1]['title'], 'Novel Title 2')

    @patch('cloudscraper.CloudScraper.get')
    def test_search_novels(self, mock_get):
        mock_get.return_value.text = '''
        <html>
            <body>
                <a href="/novel/111.html">1. Novel Search 1</a>
                <a href="/novel/222.html">22. Novel Search 2</a>
                <a href="/novel/111.html">1. Novel Search 1 (Duplicate)</a>
            </body>
        </html>
        '''
        results = self.scraper.search_novels('keyword')
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]['url'], '/novel/111.html')
        self.assertEqual(results[0]['title'], 'Novel Search 1')
        self.assertEqual(results[1]['url'], '/novel/222.html')
        self.assertEqual(results[1]['title'], 'Novel Search 2')

    @patch('cloudscraper.CloudScraper.get')
    def test_get_novel_chapters(self, mock_get):
        mock_get.return_value.text = '''
        <html>
            <body>
                <a href="/book/12345/abcdef.html">开始阅读</a>
                <a href="/book/12345/000001.html">Chapter 1</a>
                <a href="/book/12345/000002.html">Chapter 2</a>
                <a href="/book/12345/000001.html">Chapter 1 (Duplicate)</a>
            </body>
        </html>
        '''
        results = self.scraper.get_novel_chapters('12345')
        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]['url'], '/book/12345/000001.html')
        self.assertEqual(results[0]['title'], 'Chapter 1')
        self.assertEqual(results[1]['url'], '/book/12345/000002.html')
        self.assertEqual(results[1]['title'], 'Chapter 2')

if __name__ == '__main__':
    unittest.main()
