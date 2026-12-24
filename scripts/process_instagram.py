#!/usr/bin/env python3
"""Process generated videos from out/ and post to Instagram."""
import os
import json
import subprocess
import time

INSTAGRAM_ACCESS_TOKEN = os.environ.get("IG_ACCESS_TOKEN", "")
IG_PAGE_ID = os.environ.get("IG_PAGE_ID", "")
IG_INSTA_ACCOUNT_ID = os.environ.get("IG_INSTA_ACCOUNT_ID", "")
IG_API_VERSION = "v18.0"

def get_instagram_api():
    if not INSTAGRAM_ACCESS_TOKEN:
        raise ValueError("Please set IG_ACCESS_TOKEN environment variable")
    return {
        "access_token": INSTAGRAM_ACCESS_TOKEN,
        "page_id": IG_PAGE_ID,
        "insta_account_id": IG_INSTA_ACCOUNT_ID
    }

def post_to_instagram(api, video_path, caption):
    try:
        insta_id = api["insta_account_id"]
        access_token = api["access_token"]
        url = f"https://graph.facebook.com/{IG_API_VERSION}/{insta_id}/media"

        # 1. Upload video container
        resp = subprocess.run(
            ["curl", "-s", "-X", "POST", url,
             "-F", f"video_url=@{video_path}",
             "-F", f"caption={caption}",
             "-F", f"access_token={access_token}"],
            capture_output=True, text=True
        )

        result = json.loads(resp.stdout)
        if "error" in result:
            print(f"Error creating media: {result['error']['message']}")
            return False

        media_id = result.get("id")
        if not media_id:
            print(f"No media ID returned: {result}")
            return False

        time.sleep(5)  # wait for Meta to process

        # 2. Publish container
        publish_url = f"https://graph.facebook.com/{IG_API_VERSION}/{insta_id}/media_publish"
        publish_resp = subprocess.run(
            ["curl", "-s", "-X", "POST", publish_url,
             "-d", f"access_token={access_token}",
             "-d", f"media_id={media_id}"],
            capture_output=True, text=True
        )

        publish_result = json.loads(publish_resp.stdout)
        if "error" in publish_result:
            print(f"Error publishing: {publish_result['error']['message']}")
            return False

        print(f"✓ Posted to Instagram! Media ID: {media_id}")
        return True

    except Exception as e:
        print(f"✗ Failed to post to Instagram: {e}")
        return False

def main():
    video_folder = "out"
    if not os.path.exists(video_folder):
        print("No out/ directory found.")
        return

    videos = [f for f in os.listdir(video_folder) if f.endswith('.mp4')]
    if not videos:
        print("No videos found to post.")
        return

    ig_api = get_instagram_api()
    for video_name in sorted(videos):
        video_path = os.path.join(video_folder, video_name)
        caption = "New Daily Quiz & Fact! 🌍 Check your knowledge! #Shorts #Quiz #GK #Reels"
        print(f"Uploading {video_name} to Instagram...")
        post_to_instagram(ig_api, video_path, caption)
        time.sleep(5)

if __name__ == "__main__":
    main()
