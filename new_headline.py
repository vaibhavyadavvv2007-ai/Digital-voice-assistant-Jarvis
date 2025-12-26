# file: news_api.py
import requests

def get_top_headlines(country: str = "us") -> list[str]:
    url = "READ YOUR NEWS API PROVIDER HOW TO IMPLEMENT THE CODE TO GET THE HEADLINES "
    params = {
        "country": country,
        "apiKey": "USE_YOUR_OWN_API_KEY"
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()
    articles = data.get("articles", [])

    return [article.get("title") for article in articles if article.get("title")]
