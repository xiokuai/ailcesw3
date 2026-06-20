import cloudscraper
import urllib.parse
import re
from bs4 import BeautifulSoup

class AliceScraper:
    def __init__(self):
        self.scraper = cloudscraper.create_scraper()
        self.base_url = 'https://www.alicesw.org'

    def get_category_list(self, category_id='64', page=1):
        url = f'{self.base_url}/lists/{category_id}.html'
        if page > 1:
            url = f'{self.base_url}/lists/{category_id}/page/{page}.html'

        try:
            res = self.scraper.get(url)
            soup = BeautifulSoup(res.text, 'html.parser')
            results = []
            seen_urls = set()

            # Find all a tags matching the novel pattern directly
            for a_tag in soup.find_all('a', href=re.compile(r'^/novel/\d+\.html$')):
                href = a_tag['href']
                title = a_tag.text.strip()
                if title and not title.startswith('<') and href not in seen_urls:
                    seen_urls.add(href)
                    results.append({
                        'url': href,
                        'title': title
                    })

            if not results: # Fallback using raw regex just in case
                lines = res.text.split('\n')
                for line in lines:
                    match = re.search(r'<a href="(/novel/\d+\.html)"[^>]*>(.*?)</a>', line)
                    if match and not match.group(2).startswith('<'):
                         href = match.group(1)
                         if href not in seen_urls:
                             seen_urls.add(href)
                             results.append({
                                 'url': href,
                                 'title': match.group(2).strip()
                             })
            return results
        except Exception as e:
            print(f"Error fetching category: {e}")
            return []

    def search_novels(self, keyword):
        encoded_keyword = urllib.parse.quote(keyword)
        url = f'{self.base_url}/search.html?q={encoded_keyword}&f=_all'

        try:
            res = self.scraper.get(url)
            soup = BeautifulSoup(res.text, 'html.parser')
            results = []
            seen_urls = set()

            for a_tag in soup.find_all('a', href=re.compile(r'^/novel/\d+\.html$')):
                href = a_tag['href']
                title = a_tag.text.strip()
                # Clean up leading digits and check valid title
                title = re.sub(r'^\d+\.\s*', '', title)
                if title and not title.startswith('<') and href not in seen_urls:
                    seen_urls.add(href)
                    results.append({
                        'url': href,
                        'title': title
                    })
            return results
        except Exception as e:
            print(f"Error searching novels: {e}")
            return []

    def get_novel_chapters(self, novel_id):
        # novel_id e.g. '33983' from '/novel/33983.html'
        url = f'{self.base_url}/other/chapters/id/{novel_id}.html'

        try:
            res = self.scraper.get(url)
            soup = BeautifulSoup(res.text, 'html.parser')
            chapters = []
            seen_urls = set()

            for a_tag in soup.find_all('a', href=re.compile(r'^/book/\d+/[0-9a-f]+\.html$')):
                href = a_tag['href']
                title = a_tag.text.strip()
                if title and title != "开始阅读" and href not in seen_urls:
                    seen_urls.add(href)
                    chapters.append({
                        'url': href,
                        'title': title
                    })
            return chapters
        except Exception as e:
            print(f"Error fetching chapters: {e}")
            return []

if __name__ == '__main__':
    scraper = AliceScraper()
    print("Testing Category...")
    cats = scraper.get_category_list()
    print(cats[:3])

    print("\nTesting Search...")
    search = scraper.search_novels("测试")
    print(search[:3])

    print("\nTesting Chapters...")
    chaps = scraper.get_novel_chapters("33983")
    print(chaps[:3])
