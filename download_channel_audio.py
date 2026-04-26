#!/usr/bin/env python3
"""
Download audio from the N latest videos of a YouTube channel.

Usage:
    python download_channel_audio.py <channel_url> <n> [output_dir]

Requirements:
    pip install yt-dlp

Examples:
    python download_channel_audio.py https://www.youtube.com/@SomeChannel 5
    python download_channel_audio.py https://www.youtube.com/@SomeChannel 10 ./audio
"""

import sys
import os
import subprocess


def download_channel_audio(channel_url: str, n: int, output_dir: str = "./downloads") -> None:
    os.makedirs(output_dir, exist_ok=True)

    cmd = [
        "yt-dlp",
        "--playlist-end", str(n),          # only fetch the N latest entries
        "--extract-audio",
        "--audio-format", "mp3",
        "--audio-quality", "0",            # best quality
        "--output", os.path.join(output_dir, "%(upload_date)s - %(title)s.%(ext)s"),
        "--ignore-errors",                  # skip unavailable videos
        "--no-playlist-reverse",            # newest first (channel default ordering)
        channel_url,
    ]

    print(f"Downloading audio from {n} latest videos of: {channel_url}")
    print(f"Output directory: {os.path.abspath(output_dir)}\n")

    try:
        subprocess.run(cmd, check=True)
    except FileNotFoundError:
        print("Error: yt-dlp not found. Install it with:  pip install yt-dlp")
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"yt-dlp exited with code {e.returncode}")
        sys.exit(e.returncode)

    print(f"\nDone. Files saved to: {os.path.abspath(output_dir)}")


def main() -> None:
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    channel_url = sys.argv[1]
    try:
        n = int(sys.argv[2])
        if n <= 0:
            raise ValueError
    except ValueError:
        print("Error: <n> must be a positive integer")
        sys.exit(1)

    output_dir = sys.argv[3] if len(sys.argv) >= 4 else "./downloads"

    download_channel_audio(channel_url, n, output_dir)


if __name__ == "__main__":
    main()
