#!/usr/bin/env python3
"""Sum the release downloads of every public repository of the organisation into a shields.io badge.

Usage: total_downloads.py <organisation> <output.json>
Any repository that cannot be read stops the run: the badge keeps the last correct number.
"""
import json
import os
import sys
import urllib.request

API = "https://api.github.com"


def pages(path):
    page = 1
    while True:
        request = urllib.request.Request(f"{API}{path}?per_page=100&page={page}", headers={
            "Accept": "application/vnd.github+json",
            **({"Authorization": "Bearer " + os.environ["GH_TOKEN"]} if os.environ.get("GH_TOKEN") else {})})
        with urllib.request.urlopen(request, timeout=30) as response:
            items = json.load(response)
        yield from items
        if len(items) < 100:
            return
        page += 1


def short(number):
    if number < 1000:
        return str(number)
    value, unit = (number / 1000, "k") if number < 999_950 else (number / 1_000_000, "M")
    return f"{value:.1f}".removesuffix(".0") + unit


def main(org, output):
    total = 0
    for repo in pages(f"/orgs/{org}/repos"):
        if repo["private"] or repo["fork"]:
            continue
        count = sum(asset["download_count"] for release in pages(f"/repos/{org}/{repo['name']}/releases")
                    if not release["draft"] for asset in release["assets"])
        print(f"{repo['name']}: {count}")
        total += count
    if not total:
        sys.exit("no downloads found: refusing to publish a zero")
    print(f"total: {total}")
    with open(output, "w", encoding="utf-8") as file:
        json.dump({"schemaVersion": 1, "label": "downloads", "message": short(total), "color": "0f766e"}, file)
        file.write("\n")


if __name__ == "__main__":
    main(*sys.argv[1:])
