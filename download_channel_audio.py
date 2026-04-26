#!/usr/bin/env python3
"""Download audio from the N latest videos of a YouTube channel."""

import argparse
import os
import subprocess
import sys

AUDIO_FORMATS = ["mp3", "aac", "flac", "wav", "m4a", "opus"]


def download_channel_audio(
    channel_url: str,
    n: int,
    output_dir: str = "./downloads",
    audio_format: str = "mp3",
    quality: str = "0",
) -> None:
    os.makedirs(output_dir, exist_ok=True)

    cmd = [
        "yt-dlp",
        "--playlist-end", str(n),
        "--extract-audio",
        "--audio-format", audio_format,
        "--audio-quality", quality,
        "--output", os.path.join(output_dir, "%(upload_date)s - %(title)s.%(ext)s"),
        "--ignore-errors",
        "--no-playlist-reverse",
        channel_url,
    ]

    print(f"Downloading audio from {n} latest videos of: {channel_url}")
    print(f"Format: {audio_format.upper()}  |  Output: {os.path.abspath(output_dir)}\n")

    try:
        subprocess.run(cmd, check=True)
    except FileNotFoundError:
        print("Error: yt-dlp not found. Install it with:  pip install yt-dlp")
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        sys.exit(e.returncode)

    print(f"\nDone. Files saved to: {os.path.abspath(output_dir)}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Download audio from the N latest videos of a YouTube channel.",
        epilog=(
            "Examples:\n"
            "  %(prog)s https://www.youtube.com/@SomeChannel 5\n"
            "  %(prog)s https://www.youtube.com/@SomeChannel 10 --output ./audio --format flac"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("channel_url", help="YouTube channel URL")
    parser.add_argument("n", type=int, help="Number of latest videos to download")
    parser.add_argument(
        "--output", "-o", default="./downloads", metavar="DIR",
        help="Output directory (default: ./downloads)",
    )
    parser.add_argument(
        "--format", "-f", default="mp3", choices=AUDIO_FORMATS, dest="audio_format",
        help="Audio format (default: mp3)",
    )
    parser.add_argument(
        "--quality", "-q", default="0", metavar="0-9",
        help="Audio quality — 0 is best, 9 is worst (default: 0)",
    )

    args = parser.parse_args()

    if args.n <= 0:
        parser.error("<n> must be a positive integer")

    download_channel_audio(
        channel_url=args.channel_url,
        n=args.n,
        output_dir=args.output,
        audio_format=args.audio_format,
        quality=args.quality,
    )


if __name__ == "__main__":
    main()
