"""Refresh the responsive README release section from the GitHub Releases API."""
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request

REPO = os.environ.get("GITHUB_REPOSITORY", "QuietCampusLab/Kollio")


def fetch_releases():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as source:
            return json.load(source)

    releases = []
    page = 1
    while True:
        request = urllib.request.Request(
            f"https://api.github.com/repos/{REPO}/releases?per_page=100&page={page}"
        )
        if os.environ.get("GITHUB_TOKEN"):
            request.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
        request.add_header("Accept", "application/vnd.github+json")
        request.add_header("X-GitHub-Api-Version", "2022-11-28")
        with urllib.request.urlopen(request, timeout=30) as response:
            batch = json.load(response)
        releases.extend(batch)
        if len(batch) < 100:
            return releases
        page += 1


def badge_url(label, message, color, *, style="for-the-badge", logo=None):
    text = urllib.parse.quote(f"{label}-{message}", safe="-._")
    url = f"https://img.shields.io/badge/{text}-{color}?style={style}"
    if logo:
        url += f"&logo={urllib.parse.quote(logo, safe='-')}&logoColor=white"
    return url


releases = [release for release in fetch_releases() if not release.get("draft")]
apk_assets = lambda release: [
    asset for asset in release.get("assets", [])
    if asset.get("name", "").lower().endswith(".apk")
]

all_apks = [(release, asset) for release in releases for asset in apk_assets(release)]
total_downloads = sum(asset.get("download_count", 0) for _, asset in all_apks)
stable = [
    release for release in releases
    if not release.get("prerelease") and apk_assets(release)
]
if not stable:
    sys.exit("No stable release with an APK; README left unchanged.")

latest = max(stable, key=lambda release: release.get("published_at") or "")
apk = apk_assets(latest)[0]
version = latest["tag_name"]
download_url = html.escape(apk["browser_download_url"], quote=True)
release_url = html.escape(latest["html_url"], quote=True)
size_mb = apk.get("size", 0) / 1_000_000
published = (latest.get("published_at") or "")[:10]

lines = [
    '<p align="center">',
    f'  <a href="{download_url}"><img src="{html.escape(badge_url("Download", version, "2563EB", logo="android"), quote=True)}" alt="Download KOLLIO {html.escape(version)} APK"></a>',
    f'  <a href="{release_url}"><img src="{html.escape(badge_url("Release", "Notes", "334155"), quote=True)}" alt="Release notes"></a>',
    '  <a href="SECURITY.md"><img src="https://img.shields.io/badge/Security-Verify-0F766E?style=for-the-badge" alt="Verify download and signing certificate"></a>',
    '</p>',
    f'<p align="center"><a href="https://github.com/{REPO}/releases"><img src="https://img.shields.io/github/downloads/{REPO}/total?style=for-the-badge&amp;label=Total%20downloads&amp;color=16A34A" alt="Total downloads"></a></p>',
    f'<p align="center"><sub>Latest stable: <strong>{html.escape(version)}</strong> · Released {html.escape(published)} · APK {size_mb:.1f} MB</sub></p>',
    '',
    '## Releases and downloads',
    '',
    '| Version | Released | Size | Downloads | APK |',
    '| --- | --- | --- | ---: | --- |',
]
for release in sorted(releases, key=lambda r: r.get("published_at") or "", reverse=True):
    for asset in apk_assets(release):
        tag = release["tag_name"]
        note = " (latest)" if release is latest else " (pre-release)" if release.get("prerelease") else ""
        lines.append(
            f'| [{tag}]({release["html_url"]}){note} '
            f'| {(release.get("published_at") or "")[:10]} '
            f'| {asset.get("size", 0) / 1_000_000:.1f} MB '
            f'| {asset.get("download_count", 0):,} '
            f'| [Download]({asset["browser_download_url"]}) |'
        )
lines += [
    '',
    f'**Total downloads: {total_downloads:,}** · This table refreshes automatically about every six hours.',
]
block = "<!--RELEASE:START-->\n" + "\n".join(lines) + "\n<!--RELEASE:END-->"

readme_path = "README.md"
with open(readme_path, encoding="utf-8") as source:
    readme = source.read()
updated, replacements = re.subn(
    r"<!--RELEASE:START-->.*?<!--RELEASE:END-->",
    lambda _: block,
    readme,
    flags=re.S,
)
if replacements != 1:
    sys.exit("Expected exactly one release marker block in README.md; file left unchanged.")
with open(readme_path, "w", encoding="utf-8", newline="\n") as target:
    target.write(updated)
