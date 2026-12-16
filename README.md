# Trending - automatic facts and quiz Shorts (ages 13-25)

Makes original ~20 sec vertical Shorts: "did you know" facts and 3-option quizzes with a
countdown, animated text, voice, thumbnail, title, description, tags. Uploads automatically
3 times a day (2 videos each = 6/day). NOT marked "Made for Kids".

## One-time setup (about 30 min)
1. Create the YouTube channel "Trending". Verify your phone number (needed for thumbnails).
2. console.cloud.google.com -> new project -> enable "YouTube Data API v3".
3. OAuth consent screen: External, add yourself as Test user. Credentials -> Create OAuth client ID
   -> Desktop app -> download JSON -> save as client_secret.json in this folder.
4. `pip install -r requirements.txt`, then `python get_token.py` and log in. Copy the 3 printed values.
5. Create a GitHub repo and upload this folder (NOT client_secret.json).
   Settings -> Secrets -> Actions: add YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.
6. Optional but recommended: add secret ANTHROPIC_API_KEY. The channel then gets fresh facts/quizzes
   every batch instead of repeating the built-in 35 items.
7. Actions tab -> run the workflow once to test. After that it runs by itself.

## Test locally (no upload)
Install ffmpeg, then: DRY_RUN=1 VIDEOS_PER_BATCH=1 python main.py   (look in out/)
Layout-only test without internet: also set FAKE_TTS=1 (silent audio).

## Limits and honest notes
- Default API quota allows about 6 uploads/day. For 10/day request a quota increase from Google.
- Uploads from an unaudited API project are forced PRIVATE until Google audits it (same request form).
- Set the OAuth consent screen to "In production" or the login expires after 7 days.
- AI-written facts can be wrong. Spot-check weekly. Wrong facts hurt a facts channel.
- YouTube can limit "mass-produced, repetitive" content. The more variety and quality, the safer.
  Adding your own voice, footage or commentary is the best protection.
- Audience includes teens, so content avoids politics, dangerous challenges, adult topics and
  gives money content as general education only.
- gTTS voice is robotic. For a more natural voice, switch to edge-tts or a paid TTS later.
