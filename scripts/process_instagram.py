#!/usr/bin/env python3
"""Process YouTube Shorts from out/, upload to temporary host for public URL, and post to Instagram Reels."""
import os
import json
import subprocess
import time
from datetime import datetime

# ===== INSTAGRAM CONFIGURATION =====
# Make sure these are set in your GitHub Repository Secrets
INSTAGRAM_ACCESS_TOKEN = os.environ.get("IG_ACCESS_TOKEN", "")
IG_PAGE_ID = os.environ.get("IG_PAGE_ID", "")
IG_INSTA_ACCOUNT_ID = os.environ.get("IG_INSTA_ACCOUNT_ID", "")
IG_API_VERSION = "v18.0"

def upload_to_temp_host(video_path):
    """Upload video to file.io to get a public URL required by Instagram API."""
    print(f"Uploading {video_path} to temporary public host...")
    # curl -F "file=@/path/to/video.mp4" https://file.io
    resp = subprocess.run(
        ["curl", "-s", "-F", f"file=@{video_path}", "https://file.io"],
        capture_output=True, text=True
    )
    print(f"Temp Host Response: {resp.stdout}")
    try:
        data = json.loads(resp.stdout)
        if data.get("success"):
            return data.get("link")
    except Exception as e:
        print(f"Failed to parse temp host response: {e}")
    return None

def post_to_instagram(video_path, caption):
    """Post video to Instagram via Graph API."""
    try:
        # Step 1: Get public URL for the video (Instagram needs this!)
        video_url = upload_to_temp_host(video_path)
        if not video_url:
            print("❌ Failed to get public URL for video.")
            return False

        print(f"Got public video URL: {video_url}")

        # Step 2: Create Instagram Reel container
        url = f"https://graph.facebook.com/{IG_API_VERSION}/{IG_INSTA_ACCOUNT_ID}/media"
        
        print("Creating Instagram Reel container...")
        # Note: 'video_url' parameter is the public link we just got from file.io
        resp = subprocess.run(
            ["curl", "-s", "-X", "POST", url,
             "-d", f"media_type=REELS",
             "-d", f"video_url={video_url}",
             "-d", f"caption={caption}",
             "-d", f"access_token={INSTAGRAM_ACCESS_TOKEN}"],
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
        time.sleep(15)  # Give Instagram time to download and process video from URL

        # Step 3: Publish media
        publish_url = f"https://graph.facebook.com/{IG_API_VERSION}/{IG_INSTA_ACCOUNT_ID}/media_publish"
        print("Publishing Reel...")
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

def get_video_info(video_path):
    result = subprocess.run(
        ["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
         "-of", "csv=p=0", video_path],
        capture_output=True, text=True
    )
    return float(result.stdout.strip()) if result.stdout.strip() else 0

def main():
    print(f"=== YouTube to Instagram Auto-Poster ===")
    video_folder = "out"
    if not os.path.exists(video_folder):
        print(f"❌ '{video_folder}' directory not found.")
        return

    videos = [f for f in os.listdir(video_folder) if f.endswith('.mp4')]
    if not videos:
        print("ℹ️ No videos found in 'out/' folder.")
        return

    for video_name in sorted(videos):
        video_path = os.path.join(video_folder, video_name)
        duration = get_video_info(video_path)
        print(f"\nProcessing: {video_name} ({duration:.1f}s)")

        caption = "New Daily Knowledge! 🧠 #Shorts #Facts #Quiz #Knowledge"

        success = post_to_instagram(video_path, caption)
        if success:
            os.makedirs("processed", exist_ok=True)
            subprocess.run(["mv", video_path, os.path.join("processed", video_name)])
            print(f"Moved {video_name} to processed/")
        
        # Process one video per run to keep it simple and stay under rate limits
        break 

    print(f"\n=== Done ===")

if __name__ == "__main__":
    main()
