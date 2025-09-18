# Ubuntu Image Fetcher

A Python script inspired by the Ubuntu philosophy:  
*"I am because we are"* — a mindful way to collect and organize images from the web.

## Features
- **Multiple URLs**: Download several images at once.
- **Duplicate Prevention**: Uses SHA-256 hashes to skip duplicates.
- **Safety Checks**: Confirms the file is an image and limits size.
- **Graceful Error Handling**: Handles network errors without crashing.

## Requirements
- Python 3.7+
- `requests` library

Install requests if needed:
```bash
pip install requests
