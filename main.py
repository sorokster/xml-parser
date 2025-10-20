import requests
from bs4 import BeautifulSoup

def parse_news(url, output_file='news.txt'):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'lxml-xml')

    feed = soup.find('feed')
    if not feed:
        print('No feed found')
        return

    entries = feed.find_all('entry')
    if not entries:
        print('No news entries found')
        return

    with open(output_file, 'w', encoding='utf-8') as file:
        for entry in entries:
            title = entry.find('title').text.strip()
            link = entry.find('link')
            if link is not None:
                href = link.get('href')
                file.write(f'Title: {title}\nLink: {href}\n\n')
            else:
                file.write(f'Title: {title}\n\n')

    print(f"News saved to '{output_file}'")


parse_news('https://scipost.org/atom/publications/comp-ai')