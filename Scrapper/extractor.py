from urllib.parse import urljoin

def extract_text(soup):
    return [p.get_text(strip=True) for p in soup.find_all("p")]

def extract_links(soup, base_url):
    return [urljoin(base_url, a["href"]) for a in soup.find_all("a", href=True)]

def extract_images(soup, base_url):
    return [urljoin(base_url, img["src"]) for img in soup.find_all("img", src=True)]
