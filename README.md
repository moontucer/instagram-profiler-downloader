# Instagram Profile Downloader

A Python script to download all content from public Instagram profiles and organize them into separate folders.

## Features

- 📥 Downloads all posts, videos, reels, and stories from public Instagram profiles
- 📁 Automatically organizes content into folders:
  - **stories/** - All story content
  - **videos/** - All videos and reels
  - **posts/** - All images and photo posts
- 🎯 Full quality downloads
- 🔄 Handles posts with multiple images
- ⚡ Easy to use command-line interface

## Installation

1. Install Python 3.7 or higher
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Method 1: Command Line Argument

```bash
python script.py https://www.instagram.com/username/
```

or with just the username:

```bash
python script.py username
```

### Method 2: Interactive Mode

```bash
python script.py
```

Then enter the profile URL or username when prompted.

## >Examples

```bash
# Download from a profile URL
python script.py https://www.instagram.com/natgeo/

# Download using just the username
python script.py natgeo
```

## Output Structure

Downloads are saved in the following structure:

```
downloads/
└── username/
    ├── stories/          # All story content
    ├── videos/           # All videos and reels
    └── posts/            # All images and photos
```

## Important Notes

- ⚠️ This script only works with **public** Instagram profiles
- ⚠️ Stories require the profile to have active stories (stories expire after 24 hours)
- ⚠️ Rate limiting: Instagram may temporarily block requests if you download too much content too quickly
- ⚠️ Some features (like stories from profiles you don't follow) might require authentication

## Troubleshooting

### Profile is Private

If you get an error about a private profile, the script cannot access it without authentication. You would need to follow the profile first.

### No Stories Found

Stories are only available for 24 hours on Instagram. If the profile has no active stories, none will be downloaded.

### Rate Limiting

If you encounter rate limiting errors, wait a few minutes before trying again.

## Legal Disclaimer

This tool is for educational purposes only. Please respect:

- Instagram's Terms of Service
- Copyright and intellectual property rights
- Privacy of individuals
- Only download content you have permission to download

## License

MIT License - feel free to use and modify as needed.
