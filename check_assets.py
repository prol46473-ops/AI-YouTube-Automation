
import json
import os
from datetime import datetime

with open("seasons.json", encoding="utf-8") as f:
    seasons = json.load(f)

with open("assets/music/catalog.json", encoding="utf-8") as f:
    music_catalog = json.load(f)

with open("assets/video/catalog.json", encoding="utf-8") as f:
    video_catalog = json.load(f)

month = str(datetime.now().month)
season = seasons["months"][month]["theme"].lower()

music = [
    item for item in music_catalog["music"]
    if item["license_verified"]
    and os.path.isfile("assets/music/" + item["file"])
]

videos = [
    item for item in video_catalog["videos"]
    if item["approved"]
    and os.path.isfile("assets/video/" + item["file"])
]

print("Current theme:", season)
print("Available licensed music:", len(music))
print("Available approved videos:", len(videos))

if not music:
    raise Exception("No verified music available")

if not videos:
    raise Exception("No approved background videos available")

print("Assets are ready for rendering!")
