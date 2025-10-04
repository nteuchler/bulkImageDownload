import os
import requests
from bs4 import BeautifulSoup

def download_images(query, limit=20):
    # Clean query for folder naming
    folder_name = query.replace(" ", "_")
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)

    # Google Images search URL
    url = f"https://www.google.com/search?hl=en&tbm=isch&q={query}"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print("Failed to fetch page.")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    images = soup.find_all("img")
    count = 0

    for img in images:
        src = img.get("src")
        if src and src.startswith("http"):
            try:
                img_data = requests.get(src).content
                file_path = os.path.join(folder_name, f"{query}_{count + 1}.jpg")
                with open(file_path, "wb") as f:
                    f.write(img_data)
                count += 1
                print(f"Downloaded: {file_path}")
                if count >= limit:
                    break
            except Exception as e:
                print(f"Error downloading image {count + 1}: {e}")

    print(f"Downloaded {count} images for '{query}'.")

if __name__ == "__main__":
    word = input("Enter a word to search images for: ")
    download_images(word)
