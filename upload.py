
"""YouTube Data API upload helper."""

import os

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = [
    "https://www.googleapis.com/auth/youtube"
]


def service():

    creds = Credentials(
        None,
        refresh_token=os.environ["YT_REFRESH_TOKEN"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=os.environ["YT_CLIENT_ID"],
        client_secret=os.environ["YT_CLIENT_SECRET"],
        scopes=SCOPES
    )

    return build(
        "youtube",
        "v3",
        credentials=creds
    )


def upload(
    yt,
    video,
    thumb,
    title,
    desc,
    tags,
    lang="en"
):

    made_for_kids = (
        os.environ.get(
            "MADE_FOR_KIDS",
            "false"
        ).lower() == "true"
    )

    body = {
        "snippet": {
            "title": title,
            "description": desc,
            "tags": tags,
            "categoryId": "24",
            "defaultLanguage": lang,
            "defaultAudioLanguage": lang
        },

        "status": {
            "privacyStatus": os.environ.get(
                "PRIVACY",
                "private"
            ),
            "selfDeclaredMadeForKids": made_for_kids
        }
    }

    request = yt.videos().insert(
        part="snippet,status",
        body=body,
        media_body=MediaFileUpload(
            video,
            mimetype="video/mp4",
            resumable=True
        )
    )

    response = None

    while response is None:
        _, response = request.next_chunk()

    video_id = response["id"]

    try:
        yt.thumbnails().set(
            videoId=video_id,
            media_body=MediaFileUpload(thumb)
        ).execute()

    except Exception as exc:
        print("Thumbnail upload skipped:", exc)

    return video_id
