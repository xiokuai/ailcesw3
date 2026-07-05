from scraper_api import AliceScraper
import re
scraper = AliceScraper()
scraper.base_url = 'https://www.alicesw.org'

def get_novel_chapters(novel_id):
    from bs4 import BeautifulSoup
    url = f'{scraper.base_url}/other/chapters/id/{novel_id}.html'
    res = scraper.scraper.get(url)
    soup = BeautifulSoup(res.text, 'html.parser')
    chapters = []
    seen = set()

    for a_tag in soup.find_all('a', href=re.compile(r'^/book/\d+/[0-9a-f]+\.html$')):
        href = a_tag['href']
        title = a_tag.text.strip()
        if href not in seen and title != '开始阅读':
            seen.add(href)
            chapters.append({
                'url': href,
                'title': title
            })
    return chapters

print(get_novel_chapters("25377"))
