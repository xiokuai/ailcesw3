import cloudscraper
from bs4 import BeautifulSoup
import re
import urllib.parse

scraper = cloudscraper.create_scraper()
base_url = 'https://www.alicesw.org'

# 1. Test Category
print("Testing Category...")
res = scraper.get(f'{base_url}/lists/64.html')
soup = BeautifulSoup(res.text, 'html.parser')
results = []
seen = set()
for a in soup.find_all('a', href=re.compile(r'^/novel/\d+\.html$')):
    href = a['href']
    title = a.text.strip()
    if href not in seen and title and not title.startswith('<'):
        seen.add(href)
        results.append({'url': href, 'title': title})
print(results[:5])

# 2. Test Search
print("\nTesting Search...")
kw = urllib.parse.quote('测试')
res = scraper.get(f'{base_url}/search.html?q={kw}&f=_all')
soup = BeautifulSoup(res.text, 'html.parser')
results = []
seen = set()
for a in soup.find_all('a', href=re.compile(r'^/novel/\d+\.html$')):
    href = a['href']
    title = a.text.strip()
    if href not in seen and title and not title.startswith('<'):
        seen.add(href)
        results.append({'url': href, 'title': title})
print(results[:5])

# 3. Test Chapters
print("\nTesting Chapters...")
# Pick a valid novel ID from category, e.g. the first one
novel_id = re.search(r'\d+', results[0]['url']).group(0) if results else '33983'
print(f"Fetching chapters for {novel_id}")
res = scraper.get(f'{base_url}/other/chapters/id/{novel_id}.html')
soup = BeautifulSoup(res.text, 'html.parser')
chapters = []
for a in soup.find_all('a', href=re.compile(r'/book/\d+/[0-9a-f]+\.html')):
    title = a.text.strip()
    if title == '开始阅读':
        continue
    chapters.append({'url': a['href'], 'title': title})
print(chapters[:5])
