#!/usr/bin/env python3
import os
import json
import subprocess
import time

INSTAGRAM_ACCESS_TOKEN = os.environ.get("IG_ACCESS_TOKEN", "")
IG_INSTA_ACCOUNT_ID = os.environ.get("IG_INSTA_ACCOUNT_ID", "")
IG_API_VERSION = "v18.0"

def upload_to_temp_host(video_path):
    """Upload to gofile.io as a fallback."""
    print(f"Uploading {video_path} to gofile.io...")
    
    # 1. Get server
    server_resp = subprocess.run(["curl", "-s", "https://api.gofile.io/getServer"], capture_output=True, text=True)
    server_data = json.loads(server_resp.stdout)
    server = server_data["data"]["server"]
    
    # 2. Upload file
    resp = subprocess.run(
        ["curl", "-s", "-F", f"file=@{video_path}", f"https://{server}.gofile.io/uploadFile"],
        capture_output=True, text=True
    )
    
    print(f"Gofile Response: {resp.stdout}")
    data = json.loads(resp.stdout)
    if data.get("status") == "ok":
        return data["data"]["downloadPage"].replace("gofile.io/d/", "gofile.io/f/") 
        # Note: You might need to adjust this URL parsing based on exact gofile response
    return None

def post_to_instagram(video_path, caption):
    try:
        # Step 1: Upload and get URL
        video_url = upload_to_temp_host(video_path)
        if not video_url:
            print("❌ Failed to get public URL.")
            return False

        print(f"Got video URL: {video_url}")

        # Step 2: Create container
        url = f"https://graph.facebook.com/{IG_API_VERSION}/{IG_INSTA_ACCOUNT_ID}/media"
        resp = subprocess.run(
            ["curl", "-s", "-X", "POST", url,
             "-d", f"media_type=REELS",
             "-d", f"video_url={video_url}",
             "-d", f"caption={caption}",
             "-d", f"access_token={INSTAGRAM_ACCESS_TOKEN}"],
            capture_output=True, text=True
        )

        result = json.loads(resp.stdout)
        if "error" in result:
            print(f"❌ Instagram Error: {result['error']['message']}")
            return False

        media_id = result.get("id")
        time.sleep(10)

        # Step 3: Publish
        publish_url = f"https://graph.facebook.com/{IG_API_VERSION}/{IG_INSTA_ACCOUNT_ID}/media_publish"
        pub_resp = subprocess.run(
            ["curl", "-s", "-X", "POST", publish_url,
             "-d", f"access_token={INSTAGRAM_ACCESS_TOKEN}",
             "-d", f"media_id={media_id}"],
            capture_output=True, text=True
        )
        print(f"Publish Response: {pub_resp.stdout}")
        return True
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False

# ... rest of main() stays the same
