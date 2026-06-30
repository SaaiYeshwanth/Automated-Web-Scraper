import requests
from bs4 import BeautifulSoup


def scrape_website(url):

    try:
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return None

        soup = BeautifulSoup(response.text, "html.parser")

        # extract title (simple but universal)
        title = soup.title.string if soup.title else "No Title Found"

        return {
            "title": title,
            "url": url
        }

    except Exception as e:
        return {"error": str(e)}