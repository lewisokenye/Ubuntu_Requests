import requests
import os
import hashlib
from urllib.parse import urlparse

def get_filename_from_url(url):
    """Extract filename from URL or generate one if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def is_duplicate(filepath, content):
    """Check if a file with the same hash already exists to prevent duplicates."""
    if not os.path.exists(filepath):
        return False
    
    with open(filepath, "rb") as f:
        existing_hash = hashlib.sha256(f.read()).hexdigest()
    new_hash = hashlib.sha256(content).hexdigest()
    return existing_hash == new_hash

def fetch_image(url, save_dir="Fetched_Images"):
    """Fetch and save an image from the provided URL."""
    try:
        # Create directory if it doesn't exist
        os.makedirs(save_dir, exist_ok=True)

        # Fetch the image with headers
        headers = {"User-Agent": "UbuntuImageFetcher/1.0"}
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()

        # Check content-type header before saving
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} (Not an image)")
            return

        # Determine filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)

        # Prevent duplicates
        if os.path.exists(filepath) and is_duplicate(filepath, response.content):
            print(f"⟳ Duplicate skipped: {filename}")
            return

        # Save file in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Allow multiple URLs (comma-separated)
    urls = input("Please enter image URL(s), separated by commas:\n").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
