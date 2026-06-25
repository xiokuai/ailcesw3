from scraper_api import AliceScraper
from unittest.mock import patch, MagicMock

# Create a mock response
mock_res = MagicMock()
mock_res.text = """
<html>
<body>
    <a href="/novel/123.html">Test Novel 1</a>
    <a href="/novel/456.html">Test Novel 2</a>
    <a href="/book/123/abc.html">Test Chapter 1</a>
    <a href="/book/123/def.html">开始阅读</a>
    <a href="/book/123/ghi.html">Test Chapter 2</a>
</body>
</html>
"""

def test_scraper():
    scraper = AliceScraper()

    with patch.object(scraper.scraper, 'get', return_value=mock_res):
        print("Testing Category List...")
        cats = scraper.get_category_list()
        print(cats)

        print("\nTesting Search Novels...")
        search = scraper.search_novels("test")
        print(search)

        print("\nTesting Novel Chapters...")
        chapters = scraper.get_novel_chapters("123")
        print(chapters)

if __name__ == "__main__":
    test_scraper()
