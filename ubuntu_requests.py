import requests
import os
from urllib.parse import urlparse
import uuid
import hashlib

def get_file_hash(content):
    """Return an MD5 hash of the file content."""
    return hashlib.md5(content).hexdigest()

def main():
    print("🌍 Ubuntu Image Fetcher 🌍")
    print("A mindful tool for respectfully collecting images from the web.\n")
    
    # Ask user for multiple URLs (comma separated)
    urls = input("Enter image URLs (separate multiple with commas): ").split(",")
    urls = [url.strip() for url in urls if url.strip()]  # clean whitespace
    
    # Create directory
    folder = "Fetched_Images"
    os.makedirs(folder, exist_ok=True)
    
    # Keep track of downloaded hashes to avoid duplicates
    downloaded_hashes = set()
    
    for url in urls:
        print(f"\n🔗 Processing: {url}")
        try:
            headers = {"User-Agent": "Ubuntu-Spirit-App/2.0 (Community & Sharing)"}
            response = requests.get(url, headers=headers, timeout=10, stream=True)
            response.raise_for_status()
            
            # --- Check headers ---
            content_type = response.headers.get("Content-Type", "")
            content_length = response.headers.get("Content-Length")
            
            # Only allow images
            if not content_type.startswith("image/"):
                print(f"✗ Skipped: URL is not an image (Content-Type: {content_type})")
                continue
            
            # Safety check: skip overly large files (e.g., >10 MB)
            if content_length and int(content_length) > 10 * 1024 * 1024:
                print(f"✗ Skipped: File too large ({int(content_length)/1024/1024:.2f} MB)")
                continue
            
            # Read content
            content = response.content
            file_hash = get_file_hash(content)
            
            # Prevent duplicates
            if file_hash in downloaded_hashes:
                print("✗ Skipped: Duplicate image detected")
                continue
            
            downloaded_hashes.add(file_hash)
            
            # Extract filename or generate one
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename or "." not in filename:
                filename = f"image_{uuid.uuid4().hex[:8]}.jpg"
            
            filepath = os.path.join(folder, filename)
            
            with open(filepath, 'wb') as f:
                f.write(content)
            
            print(f"✓ Saved: {filepath}")
        
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error: {e}")
        except Exception as e:
            print(f"✗ Unexpected error: {e}")
    
    print("\n🤝 Task complete. Images stored with care in 'Fetched_Images'.")

if __name__ == "__main__":
    main()
