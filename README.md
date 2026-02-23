# YouTube Transcript Extractor for NeslerRomano Channel

This Python script extracts transcripts from all videos in the NeslerRomano YouTube channel and saves them to a markdown file.

## Features

- Fetches all videos from the NeslerRomano YouTube channel with proper Italian language preference
- Extracts Italian transcripts (no automatic translations)
- Creates a single markdown file with all transcripts
- Each video has its own section with title and URL
- Uses yt-dlp with Italian headers to ensure video titles are not translated

## Requirements

- Python 3.7 or higher
- Internet connection

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Simply run the script:

```bash
python get_transcripts.py
```

The script will:
1. Fetch all videos from the NeslerRomano channel
2. Download Italian transcripts for each video
3. Create a file named `neslerromano_transcripts.md` with all transcripts

## Output

The generated markdown file will have the following structure:

```markdown
# NeslerRomano YouTube Channel Transcripts

---

## Video Title 1

**Video URL:** https://www.youtube.com/watch?v=...

### Transcript

[Transcript content in Italian]

---

## Video Title 2

**Video URL:** https://www.youtube.com/watch?v=...

### Transcript

[Transcript content in Italian]

---
```

## Notes

- Only Italian transcripts are extracted (language code: 'it')
- Videos without transcripts will show a "Transcript not available" message
- The script may take some time depending on the number of videos in the channel

