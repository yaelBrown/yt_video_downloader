"""
PreReqs
    pip install yt-dlp

    2.  **Install FFmpeg:** Ensure FFmpeg is installed on your system and added to your PATH.

    This script uses the `yt-dlp` Python API. It is configured to detect if the URL you provided 
    is part of a playlist and will download the entire sequence with your requested naming 
    convention.
"""


import yt_dlp

def download_video_or_playlist(url):
    ydl_opts = {
        # Select highest quality available
        'format': 'bestvideo+bestaudio/best',
        
        # Naming: Numbers it if it's a playlist, otherwise just Title
        # %(playlist_index)s will be empty if it's a single video
        'outtmpl': '%(playlist_index|)s%(playlist_index& - |)s%(title)s.%(ext)s',
        
        # This is the "Magic" flag: 
        # It downloads the playlist if found, but won't fail if it's just a video.
        'noplaylist': False, 
        
        'merge_output_format': 'mp4',
        'quiet': False,
        'no_warnings': False,

        # Replace the path below with your actual path
        # 'ffmpeg_location': r'C:\ffmpeg\bin\ffmpeg.exe',
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            print(f"Analyzing URL: {url}")
            ydl.download([url])
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    link = input("Enter the YouTube URL: ").strip()
    download_video_or_playlist(link)