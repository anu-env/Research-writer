import requests
import time

def fetch_references(topic, limit=20):

    url = "https://api.semanticscholar.org/graph/v1/paper/search"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    params = {
        "query": topic,
        "limit": limit,
        "fields": "title,authors,year,abstract,doi"
    }

    try:
        response = requests.get(url, headers=headers, params=params)

        if response.status_code != 200:
            print("Semantic Scholar API error:", response.status_code)
            print(response.text)
            return []

        data = response.json()

        papers = []

        for paper in data.get("data", []):
            papers.append({
                "title": paper.get("title"),
                "authors": [a["name"] for a in paper.get("authors", [])],
                "year": paper.get("year"),
                "doi": paper.get("doi"),
                "abstract": paper.get("abstract")
            })

        return papers

    except Exception as e:
        print("Request failed:", e)
        return []