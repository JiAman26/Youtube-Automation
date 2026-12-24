#!/usr/bin/env python3
import os
import json
import subprocess
import time

INSTAGRAM_ACCESS_TOKEN = os.environ.get("IG_ACCESS_TOKEN", "")
IG_PAGE_ID = os.environ.get("IG_PAGE_ID", "")
IG_INSTA_ACCOUNT_ID = os.environ.get("IG_INSTA_ACCOUNT_ID", "")
IG_API_VERSION = "v18.0"

def post_to_instagram(video_path, caption):
    try:
        url = f"https://graph.facebook.com/{IG_API_VERSION}/{IG_INSTA_ACCOUNT_ID}/media"
        print(f"Sending video to Instagram API: {video_path}")

        # 1. Create media container
        resp = subprocess.run(
            ["curl", "-s", "-X", "POST", url,
             "-F", f"video_url=@{video_path}",
             "-F", f"caption={caption}",
             "-F", f"access_token={INSTAGRAM_ACCESS_TOKEN}"],
            capture_output=True, text=True
        )

        print(f"API Response (Container): {resp.stdout}")
        result = json.loads(resp.stdout)
        
        if "error" in result:
            print(f"❌ Instagram Error: {result['error']['message']}")
            return False

        media_id = result.get("id")
        if not media_id:
            print(f"❌ No media ID returned!")
            return False

        print(f"Container created successfully. Media ID: {media_id}. Waiting for processing...")
        time.sleep(10)  # Give Instagram time to process video

        # 2. Publish media
        publish_url = f"https://graph.facebook.com/{IG_API_VERSION}/{IG_INSTA_ACCOUNT_ID}/media_publish"
        publish_resp = subprocess.run(
            ["curl", "-s", "-X", "POST", publish_url,
             "-d", f"access_token={INSTAGRAM_ACCESS_TOKEN}",
             "-d", f"media_id={media_id}"],
            capture_output=True, text=True
        )

        print(f"API Response (Publish): {publish_resp.stdout}")
        publish_result = json.loads(publish_resp.stdout)

        if "error" in publish_result:
            print(f"❌ Publish Error: {publish_result['error']['message']}")
            return False

        print(f"✅ Successfully published Reel to Instagram!")
        return True

    except Exception as e:
        print(f"❌ Exception during post: {e}")
        return False

def main():
    if not INSTAGRAM_ACCESS_TOKEN or not IG_INSTA_ACCOUNT_ID:
        print("❌ Missing Instagram environment variables!")
        return

    video_folder = "out"
    if not os.path.exists(video_folder):
        print("❌ 'out/' folder not found.")
        return

    videos = [f for f in os.listdir(video_folder) if f.endswith('.mp4')]
    if not videos:
        print("ℹ️ No videos found in 'out/' folder.")
        return

    for video_name in sorted(videos):
        video_path = os.path.join(video_folder, video_name)
        caption = "New Daily Knowledge! 🧠 #Shorts #Facts #Quiz #Knowledge"
        
        success = post_to_instagram(video_path, caption)
        if success:
            os.makedirs("processed", exist_ok=True)
            subprocess.run(["mv", video_path, os.path.join("processed", video_name)])
            print(f"Moved {video_name} to processed/")
        break  # Process one video at a time

if __name__ == "__main__":
    main()
