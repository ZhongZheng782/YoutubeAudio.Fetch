#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generate_readme_index.py — Rebuild the root README channel index and per-channel
content pages from data/{channel}/{stem}_keyframes.md files.

The root README stays compact and contains only channel links. Each
data/{channel}/README.md contains that channel's metadata, description, and video
collection. Title/date come from yt-dlp and are cached in data/.video_metadata.json
so re-runs only look up genuinely new videos (and generation still succeeds, using
stale cached data, if a lookup is flaky).

Usage:
    python scripts/generate_readme_index.py [--readme README.md]

Intended to run in CI (see .github/workflows/update-readme-index.yml) whenever a
new/changed data/**/*_keyframes.md lands on main, but is safe to run locally too.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import quote

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data"
CACHE_PATH = DATA_DIR / ".video_metadata.json"
CHANNEL_CACHE_PATH = DATA_DIR / ".channel_metadata.json"
SOURCES_PATH = REPO_ROOT / "sources.json"
HEADER = "## 內容索引"

VIDEO_ID_RE = re.compile(r"[A-Za-z0-9_-]{11}$")

YT_DLP_ARGS = ["--js-runtimes", "node", "--remote-components", "ejs:github"]


def yt_dlp_cookie_args() -> list[str]:
    cookies_file = os.environ.get("YOUTUBE_COOKIES_FILE")
    if cookies_file:
        return ["--cookies", cookies_file]
    return []


def load_cache() -> dict[str, dict[str, Any]]:
    if CACHE_PATH.exists():
        return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
    return {}


def save_cache(cache: dict[str, dict[str, Any]]) -> None:
    CACHE_PATH.write_text(
        json.dumps(cache, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def fetch_video_meta(video_id: str) -> dict[str, Any] | None:
    """Fetch a video's title, publication data, description, duration and tags via yt-dlp."""
    proc = subprocess.run(
        ["yt-dlp", *YT_DLP_ARGS, *yt_dlp_cookie_args(), "--skip-download", "--dump-single-json",
         f"https://www.youtube.com/watch?v={video_id}"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if proc.returncode != 0:
        print(f"[generate_readme_index]   metadata lookup failed for {video_id}: {proc.stderr[:200]}")
        return None
    try:
        info = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return None
    upload_date = str(info.get("upload_date") or "")
    date = f"{upload_date[:4]}-{upload_date[4:6]}-{upload_date[6:8]}" if len(upload_date) == 8 else upload_date
    return {
        "title": str(info.get("title") or "").strip(),
        "date": date,
        "channel_name": str(info.get("channel") or "").strip(),
        "channel_url": str(info.get("channel_url") or "").strip(),
        "description": str(info.get("description") or "").strip(),
        "duration": info.get("duration"),
        "tags": info.get("tags") or [],
        "categories": info.get("categories") or [],
        "view_count": info.get("view_count"),
        "thumbnail": str(info.get("thumbnail") or ""),
    }


def load_channel_cache() -> dict[str, str]:
    """{channel_slug: description} — one YouTube "關於" description per channel."""
    if CHANNEL_CACHE_PATH.exists():
        return json.loads(CHANNEL_CACHE_PATH.read_text(encoding="utf-8"))
    return {}


def load_playlists() -> list[dict]:
    if not SOURCES_PATH.exists():
        return []
    sources = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))["sources"]
    playlists = [source for source in sources if source.get("type") == "playlist"]
    for playlist in playlists:
        videos = playlist.get("videos", [])
        if playlist.get("retention") == "selected":
            selected = set(playlist.get("selected_video_ids", []))
            playlist["videos"] = [video for video in videos if video.get("video_id") in selected]
        elif playlist.get("retention") == "latest" and playlist.get("latest_video_id"):
            playlist["videos"] = [video for video in videos if video.get("video_id") == playlist["latest_video_id"]]
    return playlists


def save_channel_cache(cache: dict[str, str]) -> None:
    CHANNEL_CACHE_PATH.write_text(
        json.dumps(cache, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def fetch_channel_description(channel_url: str) -> str | None:
    """The channel's YouTube "關於" (About) description text, or None if unavailable."""
    if not channel_url:
        return None
    about_url = channel_url.rstrip("/") + "/about"
    proc = subprocess.run(
        ["yt-dlp", *YT_DLP_ARGS, *yt_dlp_cookie_args(), "--flat-playlist",
         "--playlist-items", "1", "--dump-single-json", about_url],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    if proc.returncode != 0:
        print(f"[generate_readme_index]   description lookup failed for {channel_url}: {proc.stderr[:200]}")
        return None
    try:
        info = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return None
    description = info.get("description")
    return description.strip() if description else None


def build_index() -> tuple[dict[str, list[dict]], dict[str, str]]:
    """{channel: [{stem, video_id, title, date, md_path}, ...]}, videos sorted newest first,
    plus {channel: description} for each channel's YouTube "關於" text."""
    cache = load_cache()
    channel_cache = load_channel_cache()
    by_channel: dict[str, list[dict]] = {}
    channel_urls: dict[str, str] = {}

    for md_path in sorted(DATA_DIR.glob("*/*_keyframes.md")):
        channel = md_path.parent.name
        stem = md_path.name[: -len("_keyframes.md")]
        m = VIDEO_ID_RE.search(stem)
        if not m:
            continue
        video_id = m.group(0)

        meta = cache.get(video_id)
        if meta is None or "channel_name" not in meta or "channel_url" not in meta:
            # Also refetch entries cached before channel_name/channel_url was tracked, so
            # existing stems get backfilled with a readable channel name and a channel
            # description on the next CI run.
            print(f"[generate_readme_index] fetching metadata for {video_id} ({stem})")
            fetched = fetch_video_meta(video_id)
            if fetched is not None:
                meta = fetched
                cache[video_id] = meta
        if meta is None:
            # Lookup failed and nothing cached — still list it, just without title/date,
            # rather than silently dropping a video that does have a keyframes.md.
            meta = {"title": stem, "date": "", "channel_name": channel}

        if meta.get("channel_url"):
            channel_urls.setdefault(channel, meta["channel_url"])

        channel_videos = by_channel.setdefault(channel, [])
        if any(video["video_id"] == video_id for video in channel_videos):
            continue
        channel_videos.append({
            "stem": stem,
            "video_id": video_id,
            "title": meta["title"],
            "date": meta["date"],
            "channel_name": meta.get("channel_name", channel),
            "channel_url": meta.get("channel_url", ""),
            "md_path": md_path.relative_to(REPO_ROOT).as_posix(),
        })

    save_cache(cache)

    for videos in by_channel.values():
        videos.sort(key=lambda v: v["date"], reverse=True)

    for channel in by_channel:
        if channel_cache.get(channel):
            continue
        channel_url = channel_urls.get(channel)
        if not channel_url:
            continue
        print(f"[generate_readme_index] fetching channel description for {channel}")
        description = fetch_channel_description(channel_url)
        if description:
            channel_cache[channel] = description
    save_channel_cache(channel_cache)

    return by_channel, channel_cache


def merge_playlist_catalog(by_channel: dict[str, list[dict]]) -> list[dict]:
    """Add playlist members under their uploader channel, including unsynced videos."""
    playlists = load_playlists()
    for playlist in playlists:
        policies = playlist.get("channel_policies", [])
        for item in playlist.get("videos", []):
            policy = next((p for p in policies if
                           (item.get("channel_url") and p.get("channel_url") == item["channel_url"])
                           or (item.get("channel_id") and p.get("channel_id") == item["channel_id"])), {})
            channel = policy.get("storage_dir", playlist["channel_dir"])
            videos = by_channel.setdefault(channel, [])
            known = {video["video_id"] for video in videos}
            if item["video_id"] in known:
                for video in videos:
                    if video["video_id"] == item["video_id"]:
                        video["channel_name"] = item.get("channel_name") or policy.get("channel_name") or video["channel_name"]
                        video["channel_url"] = item.get("channel_url") or policy.get("channel_url") or video["channel_url"]
                        break
                continue
            videos.append({
                "stem": "",
                "video_id": item["video_id"],
                "title": item["title"],
                "date": item["date"],
                "channel_name": item.get("channel_name") or policy.get("channel_name") or "頻道未知",
                "channel_url": item.get("channel_url") or policy.get("channel_url") or "",
                "md_path": f"https://www.youtube.com/watch?v={item['video_id']}",
                "external": True,
            })
        videos.sort(key=lambda video: video["date"], reverse=True)
    return playlists


def source_slug(url: str) -> str:
    match = re.search(r"youtube\.com/@([^/]+)", url)
    if not match:
        return ""
    return re.sub(r"[^A-Za-z0-9]+", "-", match.group(1)).strip("-").lower()


def render_index(by_channel: dict[str, list[dict]], channel_descriptions: dict[str, str], playlists: list[dict]) -> str:
    source_config = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))["sources"]
    lines = [HEADER, "", "### Daily", ""]
    playlist_dirs = {source["channel_dir"] for source in source_config if source.get("type") == "playlist"}
    for source in source_config:
        channel = source["channel_dir"]
        if source.get("type") == "channel" and channel not in playlist_dirs:
            lines.append(f"- [{source['name']}](data/{channel}/README.md)")
        elif source.get("type") == "playlist":
            # The website exposes each playlist member channel as a Daily tab,
            # while keeping the source playlist itself under Playlist. Match
            # its channel-URL grouping across policies and catalog videos.
            groups: dict[str, tuple[str, str, str]] = {}
            for policy in source.get("channel_policies", []):
                key = policy.get("channel_url") or policy.get("channel_id") or policy.get("channel_name")
                if key:
                    channel_id = policy.get("channel_id") or policy.get("youtube_channel_id") or ""
                    if not channel_id and policy.get("channel_url"):
                        channel_id = policy["channel_url"].rstrip("/").rsplit("/", 1)[-1]
                    groups[key] = (
                        policy.get("channel_name") or key,
                        channel_id,
                        policy.get("storage_dir", channel),
                    )
            playlist = next((item for item in playlists if item["channel_dir"] == channel), source)
            for video in playlist.get("videos", []):
                key = video.get("channel_url") or video.get("channel_id") or video.get("channel_name")
                if key:
                    channel_id = video.get("channel_id") or ""
                    if not channel_id and video.get("channel_url"):
                        channel_id = video["channel_url"].rstrip("/").rsplit("/", 1)[-1]
                    groups.setdefault(key, (
                        video.get("channel_name") or key,
                        channel_id,
                        video.get("storage_dir") or channel,
                    ))
            for video in by_channel.get(channel, []):
                key = video.get("channel_url") or video.get("channel_name")
                if key:
                    channel_id = video.get("channel_id") or ""
                    if not channel_id and video.get("channel_url"):
                        channel_id = video["channel_url"].rstrip("/").rsplit("/", 1)[-1]
                    groups.setdefault(key, (
                        video.get("channel_name") or key,
                        channel_id,
                        video.get("channel_dir") or channel,
                    ))
            for display_name, _channel_id, storage_dir in groups.values():
                href = f"data/{storage_dir}/README.md"
                lines.append(f"- [{display_name}]({href})")
    lines.extend(["", "### Playlist", ""])
    for source in source_config:
        if source.get("type") == "playlist":
            playlist_url = quote(source["channel_dir"], safe="")
            href = f"https://zhongzheng782.github.io/YoutubeAudio.Fetch/?channel={playlist_url}"
            lines.append(f"- [{source['name']}]({href})")
    lines.extend(["", render_recent_week_table(source_config)])
    return "\n".join(lines).rstrip() + "\n"


def render_recent_week_table(source_config: list[dict]) -> str:
    """Render a channel-by-day table with links to each recent audio and SRT."""
    manifest_path = REPO_ROOT / "audio_manifest.json"
    if not manifest_path.exists():
        return "## 近 7 天\n\n*(目前沒有可列出的音訊)*"

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    metadata = load_cache()
    today = datetime.now().date()
    dates = [(today - timedelta(days=offset)).isoformat() for offset in range(7)]
    date_set = set(dates)

    source_names = {
        source["channel_dir"]: source.get("name", source["channel_dir"])
        for source in source_config
        if source.get("type") == "channel"
    }
    playlist_dirs: dict[str, str] = {}
    playlist_names: dict[str, str] = {}
    for source in source_config:
        if source.get("type") != "playlist":
            continue
        for policy in source.get("channel_policies", []):
            storage_dir = policy.get("storage_dir", source["channel_dir"])
            source_names[storage_dir] = policy.get("channel_name", storage_dir)
            if policy.get("channel_url"):
                playlist_dirs[policy["channel_url"]] = storage_dir
                playlist_names[policy["channel_url"]] = policy.get("channel_name", storage_dir)
    episodes: dict[str, dict[str, list[str]]] = {}
    for stem, audio_url in manifest.items():
        if "_" not in stem:
            continue
        channel, video_id = stem.rsplit("_", 1)
        meta = metadata.get(video_id, {})
        date = meta.get("date")
        if date not in date_set:
            continue
        storage_dir = playlist_dirs.get(meta.get("channel_url"), channel)
        channel_name = source_names.get(storage_dir) or playlist_names.get(meta.get("channel_url")) or meta.get("channel_name") or storage_dir
        srt = next(
            (f"data/{storage_dir}/{stem}{suffix}" for suffix in ("_FIN.srt", "_GT.srt")
             if (DATA_DIR / storage_dir / f"{stem}{suffix}").exists()),
            None,
        )
        title = (meta.get("title") or video_id).replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")
        links = [f"[音訊]({audio_url})"]
        if srt:
            links.append(f"[字幕]({srt})")
        else:
            links.append("字幕待完成")
        cell = f"{title}<br>" + " · ".join(links)
        episodes.setdefault(channel_name, {}).setdefault(date, []).append(cell)

    header = [date[5:].replace("-", "/") for date in dates]
    lines = [
        "### 近 7 天",
        "",
        "每格列出該頻道當日影片的音訊與字幕連結；字幕尚未產生時會標示待完成。",
        "",
        "| 頻道 | " + " | ".join(header) + " |",
        "| :--- | " + " | ".join([":---:"] * len(dates)) + " |",
    ]
    for channel_name in sorted(episodes):
        cells = ["<br><br>".join(episodes[channel_name].get(date, [])) or "-" for date in dates]
        lines.append(f"| {channel_name} | " + " | ".join(cells) + " |")
    if not episodes:
        lines.append("| - | " + " | ".join(["-"] * len(dates)) + " |")
    return "\n".join(lines)


def render_channel_page(channel: str, videos: list[dict], description: str | None) -> str:
    """Render metadata and the video collection for one channel."""
    display_name = videos[0]["channel_name"] or channel
    channel_url = next((video.get("channel_url", "") for video in videos if video.get("channel_url")), "")
    lines = [f"# {display_name}", "", "## 頻道資訊", "", f"- 頻道代號：`{channel}`"]
    if channel_url:
        label = "YouTube 播放清單" if channel_url in {p["url"] for p in load_playlists()} else "YouTube 頻道"
        lines.append(f"- {label}：[{channel_url}]({channel_url})")
    if description:
        lines.extend(["", "### 頻道介紹", ""])
        lines.extend(f"> {line}".rstrip() for line in description.splitlines() or [description])
    lines.extend(["", "## 影片集合", "", "| 影片 | 日期 |", "| --- | --- |"])
    for video in videos:
        title = video["title"].replace("|", "\\|")
        target = video["md_path"] if video.get("external") else Path(video["md_path"]).name
        lines.append(f"| [{title}]({target}) | {video['date']} |")
    return "\n".join(lines).rstrip() + "\n"


def write_channel_pages(by_channel: dict[str, list[dict]], channel_descriptions: dict[str, str]) -> None:
    for channel, videos in by_channel.items():
        channel_dir = DATA_DIR / channel
        channel_dir.mkdir(parents=True, exist_ok=True)
        (channel_dir / "README.md").write_text(
            render_channel_page(channel, videos, channel_descriptions.get(channel)),
            encoding="utf-8",
        )


def update_readme(readme_path: Path, section: str) -> bool:
    """Replace the HEADER..next('## '|EOF) block in-place. Returns True if changed."""
    content = readme_path.read_text(encoding="utf-8")
    if HEADER in content:
        start = content.index(HEADER)
        rest = content[start + len(HEADER):]
        m = re.search(r"\n## ", rest)
        end = start + len(HEADER) + (m.start() if m else len(rest))
        new_content = content[:start].rstrip() + "\n\n" + section.rstrip() + "\n\n" + content[end:].lstrip()
    else:
        new_content = content.rstrip() + "\n\n" + section.rstrip() + "\n"
    if new_content == content:
        return False
    readme_path.write_text(new_content, encoding="utf-8")
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--readme", default=str(REPO_ROOT / "README.md"))
    args = parser.parse_args()

    index, channel_descriptions = build_index()
    playlists = merge_playlist_catalog(index)
    write_channel_pages(index, channel_descriptions)
    section = render_index(index, channel_descriptions, playlists)
    changed = update_readme(Path(args.readme), section)
    total_videos = sum(len(v) for v in index.values())
    print(f"[generate_readme_index] {len(index)} channel(s), {total_videos} video(s) — README {'updated' if changed else 'unchanged'}")
