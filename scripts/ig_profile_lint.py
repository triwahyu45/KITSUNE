#!/usr/bin/env python3
"""Check an Instagram profile export against local copy and DM thresholds."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

HASHTAG = re.compile(r"(?<![\w#])#(\w+)")
VALUE = re.compile(r"\b(?:help|teach|build|design|make|share|create|bantu|belajar|bikin|buat|jual|bagikan)\w*\b", re.I)
CTA = re.compile(r"\b(?:click|shop|book|download|follow|message|dm|visit|subscribe|klik|pesan|ikuti|unduh|kunjungi|cek)\b", re.I)


def audit(profile):
    if not isinstance(profile, dict):
        raise ValueError("profile must be a JSON object")
    strings = {}
    for key in ("handle", "bio", "link", "caption"):
        value = profile.get(key, "")
        if not isinstance(value, str):
            raise ValueError(f"{key} must be a string")
        strings[key] = value
    dm_count = profile.get("daily_dm_count", 0)
    if type(dm_count) is not int or dm_count < 0:
        raise ValueError("daily_dm_count must be a nonnegative integer")
    tags = profile.get("hashtags", [])
    if not isinstance(tags, list) or any(
        not isinstance(tag, str) or not re.fullmatch(r"#?\w+", tag.strip()) for tag in tags
    ):
        raise ValueError("hashtags must be a list of hashtag strings")

    handle, bio, link, caption = (strings[key].strip() if key != "caption" else strings[key]
                                  for key in ("handle", "bio", "link", "caption"))
    url = urlsplit(link)
    valid_link = url.scheme in ("http", "https") and bool(url.hostname)
    bio_score = {
        "bio_present": 20 if bio else 0,
        "descriptive_length": 15 if 3 <= len(bio.split()) and len(bio) <= 150 else 0,
        "clear_value": 25 if VALUE.search(bio) else 0,
        "call_to_action": 25 if CTA.search(bio) else 0,
        "destination": 15 if valid_link else 0,
    }
    count = sum((Counter(tag.casefold() for tag in HASHTAG.findall(caption)) |
                 Counter(tag.strip().lstrip("#").casefold() for tag in tags)).values())
    errors, warnings, recommendations = [], [], []
    if not handle:
        errors.append("empty-handle")
    if not bio:
        errors.append("empty-bio")
    if len(caption) > 2200:
        errors.append("caption-too-long")
    if count > 30:
        errors.append("hashtag-limit")
    elif count > 15:
        warnings.append("too-many-hashtags")
    if count > 5:
        recommendations.append("Use at most five relevant hashtags.")
    if dm_count > 50:
        errors.append("unsafe-dm-burst")
    return {
        "bio_score": sum(bio_score.values()), "bio_score_breakdown": bio_score,
        "caption_chars": len(caption), "hashtag_count": count, "daily_dm_count": dm_count,
        "errors": errors, "warnings": warnings, "recommendations": recommendations,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failures.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = audit(json.loads(args.profile.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError) as error:
        result = {"errors": [str(error)], "warnings": []}
    result["passed"] = not (result["errors"] or args.strict and result["warnings"])
    if args.json:
        print(json.dumps(result))
    else:
        for key, value in result.items():
            print(f"{key}: {value}")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
