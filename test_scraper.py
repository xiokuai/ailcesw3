from scraper_api import AliceScraper
scraper = AliceScraper()
print(scraper.get_category_list()[:3])
print(scraper.search_novels("测试")[:3])
print(scraper.get_novel_chapters("33983")[:3])
