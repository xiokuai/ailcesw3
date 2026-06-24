from scraper_api import AliceScraper
scraper = AliceScraper()
scraper.base_url = 'https://www.alicesw.org'
print("Chapters:", scraper.get_novel_chapters("25377"))
