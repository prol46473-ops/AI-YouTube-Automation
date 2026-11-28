
import json
import random
from datetime import datetime

with open("seasons.json", encoding="utf-8") as f:
    seasons = json.load(f)

with open("assets/music/catalog.json", encoding="utf-8") as f:
    catalog = json.load(f)

month = str(datetime.now().month)
season = seasons["months"][month]

theme = season["theme"].lower()

approved = [
    track for track in catalog["music"]
    if track["license_verified"]
]

if not approved:
    raise Exception("No music with verified licenses!")

matching = [
    track for track in approved
    if theme in track["theme"]
]

if not matching:
    matching = approved

selected = random.choice(matching)

print("Season:", season["theme"])
print("Music genre:", selected["genre"])
print("Music file:", selected["file"])
