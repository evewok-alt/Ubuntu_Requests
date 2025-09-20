import requests
import os
from urllib.parse import urlparse
import hashlib

def main():
    print("Welcome to the ubuntu image fetcher")
    print("A tool for mindfully collecting images from the web\n")

    #Get one or multiple URLs
    urls = input("enter image URLs (separate multiple URLs with commas):").split(",")

    #Remove unwanted spaces
    urls = [url.strip() for url in urls if url.strip()]

    #Create directory
    os.makedirs("fetched_images", exist_ok=True)

    for url in urls:
        try:
        
            #Timeout and error handling
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            #Check to ensure content is image
            content_type = response.headers.get("content-type","")
            if not content_type.startswith("image/"):
                print(f"x Skipping {url} (not an image)")
                continue

            #Get file name from URL or generate one if there isn't one
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename:
                filename = hashlib.md5(url.encode()).hexdigest()+".jpg"

            #Check if file already exist and prevent duplicate
            filepath = os.path.join("fetched_images", filename)
            if os.path.exists(filepath):
                print(f"! Duplicate skipped: {filename}")
                continue
        
            #Save image
            with open(filepath, 'wb') as f:
                f.write(response.content)

            print(f"succesfully fetched: {filename}")
            print(f"image saved to {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"Connection error for {url}: {e}")
        except Exception as e:
            print(f"an unexpected error occured for {url}: {e}")

    print("\nConnection strengthened.Community enriched.")

if __name__=="__main__":
    main()
    
