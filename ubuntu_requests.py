import os
import hashlib
from urllib.parse import urlparse
from pathlib import Path
import requests


def is_image_response(response) -> bool:
    """
    Check Content-Type header to ensure the file is an image.
    """
    ctype = response.headers.get("Content-Type", "")
    return ctype.startswith("image/")


def hash_bytes(data: bytes) -> str:
    """
    Return SHA256 hash for the given bytes to detect duplicates.
    """
    return hashlib.sha256(data).hexdigest()


def download_image(url: str, save_dir: Path, known_hashes: set):
    """
    Download a single image with safety checks and duplicate prevention.
    Adds a User-Agent header so some servers (e.g., Wikimedia) don't reject the request.
    """
    try:
        # Add a friendly User-Agent so sites that block “empty” agents accept us
        headers = {"User-Agent": "Mozilla/5.0 (compatible; UbuntuImageFetcher/1.0)"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # 1️⃣  Safety: check Content-Type
        if not is_image_response(response):
            print(f"✗ Skipped (not an image): {url}")
            return

        # 2️⃣  Optional size check using Content-Length header
        content_len = int(response.headers.get("Content-Length", 0))
        if content_len and content_len > 20 * 1024 * 1024:  # 20 MB limit
            print(f"✗ Skipped (too large): {url}")
            return

        # Read and hash content to avoid duplicates
        data = response.content
        file_hash = hash_bytes(data)
        if file_hash in known_hashes:
            print(f"↺ Duplicate skipped: {url}")
            return
        known_hashes.add(file_hash)

        # Determine filename
        parsed = urlparse(url)
        filename = os.path.basename(parsed.path) or f"image_{len(known_hashes)}.jpg"
        filepath = save_dir / filename

        # Save the image in binary mode
        with open(filepath, "wb") as f:
            f.write(data)

        print(f"✓ Saved: {filename}  from {url}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ Unexpected error for {url}: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher – Multi URL Edition")
    print("Mindfully collecting images from the web\n")

    # Accept multiple URLs separated by spaces
    urls = input("Enter image URLs (space separated): ").split()
    if not urls:
        print("No URLs provided.")
        return

    save_dir = Path("Fetched_Images")
    save_dir.mkdir(exist_ok=True)

    known_hashes = set()  # Track file hashes to prevent duplicates

    for url in urls:
        download_image(url.strip(), save_dir, known_hashes)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
