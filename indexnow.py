"""Manually notify IndexNow of new or changed canonical pages only."""
import json
import os
import re
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

HOST = "grodionn.github.io"
ROOT = f"https://{HOST}/"
BASE = ROOT + "four-winds-roadworks/"


def select_pages(sitemap, change):
    urls = [node.text for node in ET.fromstring(sitemap).findall("{*}url/{*}loc")]
    if not urls or any(not url or not url.startswith(BASE) or
                       not re.fullmatch(r"([a-z0-9-]+/)*", url[len(BASE):]) for url in urls):
        raise ValueError("Invalid canonical URL in the Roadworks sitemap")
    if len(urls) > 10000 or len(urls) != len(set(urls)):
        raise ValueError("Check sitemap size and duplicates")
    if change == "initial-launch":
        return urls
    requested = list(dict.fromkeys(BASE + path.lstrip("/") for path in change.split()))
    if not requested or not set(requested).issubset(urls):
        raise ValueError("Supply only paths listed in the live sitemap")
    return requested


def get(url):
    with urllib.request.urlopen(url, timeout=30) as response:
        if response.geturl() != url or response.status != 200:
            raise RuntimeError("Unexpected URL or status")
        return response.read()


def main():
    key = os.environ["INDEXNOW_KEY"]
    if not re.fullmatch("[a-f0-9]{32}", key) or get(ROOT + key + ".txt") != key.encode():
        raise RuntimeError("Wait for the verification file to be deployed")
    urls = select_pages(get(BASE + "sitemap.xml"), os.environ["CHANGED_PAGES"])
    print(f"Verified key and {len(urls)} sitemap URLs.", flush=True)
    request = urllib.request.Request(
        "https://yandex.com/indexnow",
        data=json.dumps({"host": HOST, "key": key, "urlList": urls}).encode(),
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    try:
        with urllib.request.urlopen(request, timeout=45) as response:
            status = response.status
            if response.geturl() != request.full_url or status not in (200, 202):
                raise RuntimeError(f"Unexpected IndexNow response, HTTP {status}")
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"IndexNow HTTP {exc.code}. Check for an existing submission before retrying.")
    print(f"Yandex IndexNow received {len(urls)} URLs (HTTP {status}). Check indexing in Webmaster.")


if __name__ == "__main__":
    main()
