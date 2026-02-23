from youtube_transcript_api import YouTubeTranscriptApi
import whisper
import yt_dlp
import os

# video_id = "VxJFjiTxp0s"

def download_audio(video_id, output_path="audio"):
    url = f"https://www.youtube.com/watch?v={video_id}"
    
    os.makedirs(output_path, exist_ok=True)
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{output_path}/{video_id}.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    return f"{output_path}/{video_id}.mp3"

def audio_to_text(audio_path):
    model = whisper.load_model("base")
    result = model.transcribe(audio_path, language="en")
    return result["text"]

def transcribe_video(video_id):
    try:
        print("Downloading audio...")
        audio_path = download_audio(video_id)

        print("Transcribing audio...")
        transcript = audio_to_text(audio_path)

        print("Done.")
        return transcript

    except Exception as e:
        print("Error:", e)
        return None

def load_transcript(video_id):
    cache_dir = "transcripts"
    cache_path = os.path.join(cache_dir, f"{video_id}.txt")

    # Return cached transcript if available
    if os.path.exists(cache_path):
        print(f"📄 Using cached transcript for {video_id}")
        with open(cache_path, "r", encoding="utf-8") as f:
            return f.read()

    # Fetch fresh transcript
    transcript = None
    try:
        ytt_api = YouTubeTranscriptApi()
        result = ytt_api.fetch(video_id)
        transcript = " ".join([t.text for t in result])
    except:
        print("Transcript unavailable. Using Whisper fallback...")
        transcript = transcribe_video(video_id)
        audio_file = f"audio/{video_id}.mp3"
        if os.path.exists(audio_file):
            os.remove(audio_file)

    # Cache the transcript for future use
    if transcript:
        os.makedirs(cache_dir, exist_ok=True)
        with open(cache_path, "w", encoding="utf-8") as f:
            f.write(transcript)
        print(f"💾 Cached transcript for {video_id}")

    return transcript

# load_transcript(video_id)