"""Compare the staged dashboard pages and assets with their published bytes."""
from concurrent.futures import ThreadPoolExecutor
import http.client
import os
from pathlib import Path
import sys
import time
from urllib.parse import quote
from urllib.request import urlopen


def fetch(path, limit):
    url = "https://owensreo.github.io/" + quote(path) + "?run=" + os.environ["GITHUB_RUN_ID"]
    with urlopen(url, timeout=12) as response:
        if response.status != 200 or response.url != url:
            raise ValueError("unexpected asset response")
        return response.read(limit + 1)


def matches(root, read=fetch):
    def compare(file):
        data = file.read_bytes()
        try:
            path = file.relative_to(root).as_posix()
            if file.name == "index.html":
                # Compare the directory URL visitors use, including trailing slash.
                path = path.removesuffix("index.html")
            return data == read(path, len(data))
        except (OSError, ValueError, http.client.HTTPException):
            return False

    files = [f for f in root.rglob("*") if f.is_file()]
    if not files:
        return False
    with ThreadPoolExecutor(max_workers=5) as pool:
        return all(pool.map(compare, files))


if __name__ == "__main__":
    for attempt in range(3):
        if attempt:
            time.sleep(5)
        if matches(Path(sys.argv[1])):
            sys.exit(0)
    sys.exit("Published dashboard pages or assets differ or were unavailable")
