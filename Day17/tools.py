from bs4 import BeautifulSoup
from requests import get


def search_web(query, max_results=10):
    """
    Search the web using a search engine and return the top results.
    """
    search_url = f"https://www.google.com/search?q={query}&num={max_results}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"
    }
    response = get(search_url, headers=headers)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        results = []
        for g in soup.find_all('div', class_='tF2Cxc'):
            title = g.find('h3').text
            link = g.find('a')['href']
            snippet = g.find('span', class_='aCOpRe').text
            results.append({'title': title, 'link': link, 'snippet': snippet})
        return results
    else:
        print(f"Error: {response.status_code}")
        return []
