import yt_dlp
# import json
# import os

def fetch_videos(channel_id):
    channel_url = f"https://www.youtube.com/{channel_id}/videos"
    ydl_opts = {
        # "extract_flat": False, #first page
        "extract_flat": "in_playlist",
        "quiet": True, #Not to print in terminal
        "skip_download": True, # Donot download
        "playlistend": None, #limiter of videos
        "js_runtimes": {
            "node": {
                "path": r"C:\Program Files\nodejs\node.exe"
            }
        }
    }

    #return a json containgin entires
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(channel_url, download=False)

    videos = []
    for entry in info["entries"]:
        videos.append({
            "title": entry.get("title"),
            "url": f"https://www.youtube.com/watch?v={entry.get('id')}",
            "video_id": entry.get("id"),
            "description": entry.get("description", "")
        })

   
    # with open("dummy.json", "w", encoding="utf-8") as f:
    #     json.dump(videos, f, indent=2, ensure_ascii=False)

    return videos

# print(len(fetch_videos("@krishnaik06")))
# print(len(fetch_videos("https://www.youtube.com/@krishnaik06/videos")))
# print(fetch_videos("https://www.youtube.com/@krishnaik06/videos"))