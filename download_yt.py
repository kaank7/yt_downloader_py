import sys
from yt_dlp import YoutubeDL

def download_best(url: str, output_dir: str = ".") -> None:
    ydl_opts = {
        # Best video + best audio; fall back to best single file if needed
        "format": "bv*+ba/b",
        # Save with title + id to avoid collisions
        "outtmpl": f"{output_dir}/%(title)s [%(id)s].%(ext)s",
        # Merge to MP4 when possible (otherwise yt-dlp may choose mkv)
        "merge_output_format": "mp4",
        # Be nicer for filenames across OSes
        "restrictfilenames": True,
        # Show progress
        "noprogress": False,
        "quiet": False,
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python download.py <youtube_url> [output_dir]")
        raise SystemExit(1)

    url = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) >= 3 else "."
    download_best(url, output_dir)

# cmd > python download_yt.py "https://www.youtube.com/watch?v=yRhaqvNRBEY" downloads