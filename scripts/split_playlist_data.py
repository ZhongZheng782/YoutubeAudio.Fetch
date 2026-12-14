#!/usr/bin/env python3
"""Move playlist-source assets into folders for their actual YouTube channels.

Playlist stems and release names remain stable for audio and Whisper compatibility;
only the files' data/{channel}/ storage directories change.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")


def transcript_source(path: Path) -> str:
    """Return the source recorded in an SRT's metadata header, if present."""
    try:
        for line in path.read_text(encoding="utf-8").splitlines()[:8]:
            if line.startswith("Source:"):
                return line.partition(":")[2].strip()
    except (OSError, UnicodeError):
        pass
    return ""


def transcript_language(path: Path) -> str:
    """Return the language recorded in an SRT's metadata header, if present."""
    try:
        for line in path.read_text(encoding="utf-8").splitlines()[:8]:
            if line.startswith("Language:"):
                return line.partition(":")[2].strip()
    except (OSError, UnicodeError):
        pass
    return ""


def should_replace_transcript(incoming: Path, existing: Path, language: str = "zh") -> bool | None:
    """Prefer current source transcripts and matching-language YouTube captions."""
    if not incoming.name.endswith("_FIN.srt") or not existing.name.endswith("_FIN.srt"):
        return None
    incoming_source = transcript_source(incoming)
    existing_source = transcript_source(existing)
    incoming_whisper = re.search(r"_exp\d+$", incoming_source) is not None
    existing_whisper = re.search(r"_exp\d+$", existing_source) is not None
    incoming_youtube = "_youtube-transcript-" in incoming_source
    existing_youtube = "_youtube-transcript-" in existing_source
    if incoming_whisper and existing_whisper and incoming_source and incoming_source == existing_source:
        incoming_language = transcript_language(incoming)
        return bool(incoming_language) and incoming_language == transcript_language(existing)
    if incoming_whisper and existing_youtube:
        return not language_matches(transcript_language(existing), language)
    if incoming_youtube and existing_whisper:
        return language_matches(transcript_language(incoming), language)
    return None


def language_matches(actual: str, expected: str) -> bool:
    """Compare a transcript language tag with the configured single language."""
    aliases = {
        "zh": {"zh", "zh-tw", "zh-hant", "zh-hans", "zh-cn", "zh-hk", "zh-mo"},
        "en": {"en", "en-us", "en-gb", "en-au", "en-ca"},
    }
    actual = actual.strip().casefold()
    expected = expected.strip().casefold()
    if expected in aliases:
        return actual in aliases[expected]
    return actual == expected or actual.split("-")[0] == expected.split("-")[0]


def playlist_channel_map() -> tuple[dict[str, str], dict[str, str]]:
    config = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    metadata_path = DATA_DIR / ".video_metadata.json"
    metadata = json.loads(metadata_path.read_text(encoding="utf-8")) if metadata_path.exists() else {}
    by_url: dict[str, str] = {}
    by_video: dict[str, str] = {}
    for source in config.get("sources", []):
        if source.get("type") != "playlist":
            continue
        policy_by_url = {}
        policy_by_id = {}
        for policy in source.get("channel_policies", []):
            storage_dir = policy.get("storage_dir")
            if not storage_dir:
                continue
            if policy.get("channel_url"):
                by_url[policy["channel_url"]] = storage_dir
                policy_by_url[policy["channel_url"]] = storage_dir
            if policy.get("channel_id"):
                policy_by_id[policy["channel_id"]] = storage_dir
        for video in source.get("videos", []):
            video_id = video.get("video_id")
            meta = metadata.get(video_id, {})
            storage_dir = policy_by_url.get(video.get("channel_url") or meta.get("channel_url"))
            storage_dir = storage_dir or policy_by_id.get(video.get("channel_id") or meta.get("channel_id"))
            if video_id and storage_dir:
                by_video[video_id] = storage_dir
    for video_id, meta in metadata.items():
        storage_dir = by_url.get(meta.get("channel_url"))
        if storage_dir:
            by_video[video_id] = storage_dir
    return by_url, by_video


def should_replace_keyframe_index(incoming: Path, existing: Path) -> bool | None:
    """Prefer the keyframe index tied to the more authoritative transcript."""
    def transcript_link(path: Path) -> str:
        try:
            for line in path.read_text(encoding="utf-8").splitlines()[:8]:
                if line.startswith("- 來源逐字稿:"):
                    match = re.search(r"\(([^)]+\.srt)\)", line)
                    return match.group(1) if match else ""
        except (OSError, UnicodeError):
            pass
        return ""

    incoming_source = transcript_link(incoming)
    existing_source = transcript_link(existing)
    if not incoming_source or not existing_source:
        return None
    if incoming_source == existing_source:
        return True
    if incoming_source.endswith("_GT.srt") and existing_source.endswith("_FIN.srt"):
        return True
    if incoming_source.endswith("_FIN.srt") and existing_source.endswith("_GT.srt"):
        return False
    return None


def destination_for(path: Path, source_dir: str, by_url: dict[str, str], by_video: dict[str, str]) -> Path | None:
    prefix = f"{source_dir}_"
    if not path.name.startswith(prefix):
        return None
    remainder = path.name[len(prefix):]
    video_id = remainder[:11]
    if not VIDEO_ID_RE.fullmatch(video_id):
        return None
    storage_dir = by_video.get(video_id)
    if not storage_dir:
        return None
    return DATA_DIR / storage_dir / path.name


def split_playlist_data(*, apply: bool) -> int:
    config = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    metadata_path = DATA_DIR / ".video_metadata.json"
    metadata = json.loads(metadata_path.read_text(encoding="utf-8")) if metadata_path.exists() else {}
    by_url, by_video = playlist_channel_map()
    moved = 0

    for source in config.get("sources", []):
        if source.get("type") != "playlist":
            continue
        source_dir = DATA_DIR / source["channel_dir"]
        if not source_dir.exists():
            continue
        for path in sorted(source_dir.iterdir()):
            if path.name == "README.md":
                continue
            destination = destination_for(path, source["channel_dir"], by_url, by_video)
            if destination is None:
                print(f"[split_playlist_data] no channel mapping; leaving {path.relative_to(ROOT)}")
                continue
            destination.parent.mkdir(parents=True, exist_ok=True)
            if destination.exists():
                if path.is_file() and destination.is_file() and path.read_bytes() == destination.read_bytes():
                    if apply:
                        path.unlink()
                    print(f"[split_playlist_data] duplicate removed: {path.relative_to(ROOT)}")
                    continue
                preferred_language = "zh"
                policy = next((
                    item for item in source.get("channel_policies", [])
                    if item.get("storage_dir", source["channel_dir"]) == destination.parent.name
                ), {})
                preferred_language = policy.get("transcript_language", source.get("transcript_language", preferred_language))
                if path.is_file() and destination.is_file() and path.read_bytes() == destination.read_bytes():
                    print(f"[split_playlist_data] identical file already exists; removing duplicate: {path.relative_to(ROOT)}")
                    if apply:
                        path.unlink()
                    moved += 1
                    continue
                replace_existing = should_replace_transcript(path, destination, preferred_language) if path.is_file() and destination.is_file() else None
                if replace_existing is not None:
                    if replace_existing:
                        print(f"[split_playlist_data] replacing existing transcript with preferred incoming version: {destination.relative_to(ROOT)}")
                        if apply:
                            destination.unlink()
                            path.rename(destination)
                            stem = destination.name.removesuffix("_FIN.srt")
                            stale_md = destination.with_name(f"{stem}_keyframes.md")
                            stale_frames = destination.with_name(f"{stem}_keyframes")
                            stale_md.unlink(missing_ok=True)
                            if stale_frames.is_dir():
                                shutil.rmtree(stale_frames)
                    else:
                        print(f"[split_playlist_data] keeping existing transcript; removing duplicate incoming file: {path.relative_to(ROOT)}")
                        if apply:
                            path.unlink()
                    moved += 1
                    continue
                if path.is_dir() and destination.is_dir():
                    print(f"[split_playlist_data] merging incoming directory into existing: {destination.relative_to(ROOT)}")
                    if apply:
                        shutil.copytree(path, destination, dirs_exist_ok=True)
                        shutil.rmtree(path)
                    moved += 1
                    continue
                if path.is_file() and destination.is_file() and path.name.endswith("_keyframes.md"):
                    replace_index = should_replace_keyframe_index(path, destination)
                    if replace_index is not None:
                        if replace_index:
                            print(f"[split_playlist_data] replacing keyframe index with preferred incoming version: {destination.relative_to(ROOT)}")
                            if apply:
                                destination.unlink()
                                path.rename(destination)
                        else:
                            print(f"[split_playlist_data] keeping existing keyframe index: {destination.relative_to(ROOT)}")
                            if apply:
                                path.unlink()
                        moved += 1
                        continue
                raise FileExistsError(f"refusing to overwrite {destination.relative_to(ROOT)}")
            print(f"[split_playlist_data] {path.relative_to(ROOT)} -> {destination.relative_to(ROOT)}")
            if apply:
                path.rename(destination)
            moved += 1
        if apply:
            readme = source_dir / "README.md"
            if readme.exists():
                readme.unlink()
            try:
                source_dir.rmdir()
            except OSError:
                pass
    return moved


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Perform moves; otherwise print the planned moves")
    args = parser.parse_args()
    count = split_playlist_data(apply=args.apply)
    print(f"[split_playlist_data] {'moved' if args.apply else 'would move'} {count} item(s)")
