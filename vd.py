import os
import yt_dlp

def download(url, folder="Downloads"):
    os.makedirs(folder, exist_ok=True)
    options = {
        "outtmpl": os.path.join(folder, "%(title)s.%(ext)s"),
        "format": "bestvideo+bestaudio/best",   # best quality, falls back to a single stream
        "merge_output_format": "mp4",
        "noplaylist": True,                      # only the one video, not the whole playlist
    }
    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    while True:
        link = input("Paste video link (or 'q' to quit): ").strip()
        if link.lower() == "q":
            break
        if not link:
            continue
        try:
            download(link)
            print("Done! Saved in the 'Downloads' folder.\n")
        except Exception as e:
            print(f"Failed: {e}\n")