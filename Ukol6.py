import sys
import re
import requests


def download_url_and_get_all_hrefs(url):
    hrefs = []
    response = requests.get(url)
    if response.status_code == 200:
        html = response.content.decode('utf-8', errors='ignore')
        hrefs = re.findall(r'<a[^>]*href="([^"]*)"', html)
    return hrefs


if __name__ == "__main__":
    try:
        url = sys.argv[1]
        hrefs = download_url_and_get_all_hrefs(url)
        print(hrefs)
    except Exception as e:
        print(f"Program skoncil chybou: {e}")