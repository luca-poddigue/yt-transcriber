#!/usr/bin/env python3
"""
YouTube Channel Transcript Extractor
Fetches transcripts from all videos in the NeslerRomano YouTube channel
and saves them to a markdown file.
"""

from youtube_transcript_api import YouTubeTranscriptApi
import yt_dlp
import sys

from youtube_transcript_api.proxies import WebshareProxyConfig


def get_channel_videos(channel_username):
    """
    Get all video IDs from a YouTube channel with Italian language preference.

    Args:
        channel_username: YouTube channel username (e.g., 'NeslerRomano')

    Returns:
        List of dictionaries containing video information
    """
    print(f"Fetching videos from channel: {channel_username}")
    videos = []

    try:
        # Configure yt-dlp with Italian language preference
        ydl_opts = {
            'quiet': True,
            'extract_flat': True,
            'skip_download': True,
            'no_warnings': True,
            'extractor_args': {
                'youtube': {
                    'lang': ['it'],
                }
            },
            'headers': {
                'Accept-Language': 'it-IT,it;q=0.9',
            }
        }

        channel_url = f"https://www.youtube.com/@{channel_username}/videos"

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Extracting channel info from: {channel_url}")
            channel_info = ydl.extract_info(channel_url, download=False)

            if 'entries' in channel_info:
                for video in channel_info['entries']:
                    if video:
                        video_id = video.get('id')
                        title = video.get('title')

                        if video_id and title:
                            videos.append({
                                'id': video_id,
                                'title': title,
                                'url': f"https://www.youtube.com/watch?v={video_id}"
                            })
                            print(f"Found: {title}")

    except Exception as e:
        print(f"Error fetching channel videos: {e}")
        sys.exit(1)

    return videos

def get_transcript(video_id, language='it'):
    """
    Get transcript for a specific video in Italian.

    Args:
        video_id: YouTube video ID
        language: Language code (default: 'it' for Italian)

    Returns:
        Transcript text or None if not available
    """
    try:
        # Create API instance and get transcript list
        api = YouTubeTranscriptApi(
            proxy_config=WebshareProxyConfig(
                proxy_username="uzronikm",
                proxy_password="20gymdx35qi2",
            )
        )
        transcript_list = api.list(video_id)

        # Find and fetch Italian transcript (no translations)
        transcript = transcript_list.find_transcript([language])
        fetched_transcript = transcript.fetch()

        # Format the transcript - convert FetchedTranscript to text
        transcript_text = ""
        for snippet in fetched_transcript:
            transcript_text += snippet.text + " "

        return transcript_text.strip()

    except Exception as e:
        print(f"  Warning: Could not get transcript - {e}")
        return None

def create_markdown_file(videos, output_file='transcripts.md'):
    """
    Create a markdown file with all transcripts.

    Args:
        videos: List of video dictionaries
        output_file: Output markdown file name
    """
    print(f"\nCreating markdown file: {output_file}")

    with open(output_file, 'w', encoding='utf-8') as f:
        # Write header
        f.write("# NeslerRomano YouTube Channel Transcripts\n\n")
        f.write("---\n\n")

        # Process each video
        for i, video in enumerate(videos, 1):
            print(f"\nProcessing ({i}/{len(videos)}): {video['title']}")

            # Write section header
            f.write(f"## {video['title']}\n\n")
            f.write(f"**Video URL:** {video['url']}\n\n")

            # Get and write transcript
            transcript = get_transcript(video['id'])

            if transcript:
                f.write("### Transcript\n\n")
                f.write(transcript)
                f.write("\n\n")
                print(f"  ✓ Transcript added")
            else:
                f.write("*Transcript not available for this video.*\n\n")
                print(f"  ✗ Transcript not available")

            f.write("---\n\n")

    print(f"\n✓ Successfully created {output_file}")

def main():
    """Main function to orchestrate the transcript extraction."""
    channel_username = "NeslerRomano"
    output_file = "neslerromano_transcripts.md"

    print("=" * 60)
    print("YouTube Channel Transcript Extractor")
    print("=" * 60)
    print(f"Channel: {channel_username}")
    print(f"Output: {output_file}")
    print(f"Language: Italian (it)")
    print("=" * 60)
    print()

    # Get all videos from the channel
    videos = get_channel_videos(channel_username)

    if not videos:
        print("No videos found!")
        sys.exit(1)

    print(f"\nFound {len(videos)} videos")

    # Create markdown file with transcripts
    create_markdown_file(videos, output_file)

    print("\n" + "=" * 60)
    print("Done!")
    print("=" * 60)

if __name__ == "__main__":
    main()

