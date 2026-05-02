import requests
import os
from natsort import natsorted

ITEM_ID = "shingeki-no-kyojin_aot"
BASE_DOWNLOAD_URL = "https://archive.org/download/"
SAVE_DIR = "AOT_Videos"

if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)


def download_all_aot():
    url = f"https://archive.org/metadata/{ITEM_ID}/files"
    response = requests.get(url)
    data = response.json()

    files = [f.get('name') for f in data.get('result', []) if f.get('name', '').endswith('.ia.mp4')]

    sorted_files = natsorted(files)

    for file_path in sorted_files:
        local_path = os.path.join(SAVE_DIR, file_path)
        os.makedirs(os.path.dirname(local_path), exist_ok=True)

        if os.path.exists(local_path):
            print(f"File exists，skipped: {file_path}")
            continue

        print(f"Downloading: {file_path}")
        full_url = f"{BASE_DOWNLOAD_URL}{ITEM_ID}/{file_path}"

        try:
            with requests.get(full_url, stream=True) as r:
                r.raise_for_status()
                with open(local_path, 'wb') as f:
                    for chunk in r.iter_content(chunk_size=1024 * 1024):
                        if chunk:
                            f.write(chunk)
            print(f"Successful: {file_path}")
        except Exception as e:
            print(f"Failed {file_path}: {e}")


if __name__ == "__main__":
    download_all_aot()