from scraper_api import AliceScraper
scraper = AliceScraper()
scraper.base_url = 'https://www.alicesw.org'
print("Categories:", scraper.get_category_list())
print("Search:", scraper.search_novels("测试"))
