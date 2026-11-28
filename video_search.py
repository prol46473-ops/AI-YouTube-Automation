
import os
import json
import requests
import random

API_KEY = os.environ["PIXABAY_API_KEY"]

with open("seasons.json", encoding="utf-8") as f:
    seasons = json.load(f)

from datetime import datetime

month = str(datetime.now().month)
season = seasons["months"][month]

query = random.choice(season["video_search"])

url = "https://pixabay.com/api/videos/"

response = requests.get(
    url,
    params={
        "key": API_KEY,
        "q": query,
        "video_type": "film",
        "safesearch": "true",
        "per_page": 20
    },
    timeout=30
)

response.raise_for_status()
results = response.json()["hits"]

if not results:
    raise Exception("No suitable videos found")

video = random.choice(results)

print("Selected theme:", season["theme"])
print("Selected video ID:", video["id"])
print("Video duration:", video["duration"])
