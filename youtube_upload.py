
import os
import json
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

CLIENT_ID = os.environ["YOUTUBE_CLIENT_ID"]
CLIENT_SECRET = os.environ["YOUTUBE_CLIENT_SECRET"]
REFRESH_TOKEN = os.environ["YOUTUBE_REFRESH_TOKEN"]

credentials = Credentials(
    token=None,
    refresh_token=REFRESH_TOKEN,
    token_uri="https://oauth2.googleapis.com/token",
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    scopes=["https://www.googleapis.com/auth/youtube.upload"]
)

youtube = build("youtube", "v3", credentials=credentials)

def upload_video(filename, title, description):
    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title,
                "description": description,
                "categoryId": "10"
            },
            "status": {
                "privacyStatus": "private"
            }
        },
        media_body=MediaFileUpload(
            filename,
            mimetype="video/mp4",
            resumable=True
        )
    )

    response = request.execute()
    print("Uploaded video:", response["id"])

if __name__ == "__main__":
    upload_video(
        "output/video.mp4",
        "Seasonal Relaxing Music",
        "Relaxing seasonal music and beautiful ambience."
    )
