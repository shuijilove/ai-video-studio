#!/usr/bin/env python3
"""Check the creative and technical structure of an AI video project."""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

REQUIRED_CREATIVE = [
    Path("creative/brief.md"),
    Path("creative/look-bible.md"),
    Path("creative/storyboard.md"),
    Path("creative/shot-manifest.json"),
]


def run_ffprobe(path: Path) -> dict[str, Any] | None:
    if not shutil.which("ffprobe"):
        return None
    command = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration:stream=width,height,r_frame_rate,codec_name",
        "-of",
        "json",
        str(path),
    ]
    try:
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        return json.loads(result.stdout)
    except (OSError, subprocess.CalledProcessError, json.JSONDecodeError):
        return None


def load_manifest(path: Path) -> tuple[list[dict[str, Any]] | None, str | None]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return None, str(exc)
    if not isinstance(value, list):
        return None, "shot-manifest.json must contain a JSON array"
    if not all(isinstance(item, dict) for item in value):
        return None, "every shot must be a JSON object"
    return value, None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="video project directory")
    args = parser.parse_args()
    root = Path(args.root).resolve()

    missing = [str(item) for item in REQUIRED_CREATIVE if not (root / item).is_file()]
    report: dict[str, Any] = {
        "root": str(root),
        "missingCreativeFiles": missing,
        "hasSourceDirectory": any((root / name).is_dir() for name in ("src", "app", "pages")),
        "hasPublicDirectory": (root / "public").is_dir(),
        "media": [],
        "manifest": {"valid": False, "shotCount": 0, "errors": []},
    }

    manifest_path = root / "creative/shot-manifest.json"
    if manifest_path.is_file():
        shots, error = load_manifest(manifest_path)
        if error:
            report["manifest"]["errors"].append(error)
        else:
            required_keys = {"id", "purpose", "durationSec"}
            invalid = [shot.get("id", index) for index, shot in enumerate(shots or []) if not required_keys.issubset(shot)]
            report["manifest"].update({
                "valid": not invalid,
                "shotCount": len(shots or []),
                "invalidShots": invalid,
            })
            if invalid:
                report["manifest"]["errors"].append("shots require id, purpose, and durationSec")

    for folder in (root / "out", root / "public", root / "assets"):
        if not folder.is_dir():
            continue
        for media_path in sorted(folder.rglob("*")):
            if media_path.suffix.lower() not in {".mp4", ".mov", ".webm", ".m4v", ".mp3", ".wav", ".m4a"}:
                continue
            item: dict[str, Any] = {
                "path": str(media_path.relative_to(root)),
                "bytes": media_path.stat().st_size,
            }
            probe = run_ffprobe(media_path)
            if probe is not None:
                item["probe"] = probe
            report["media"].append(item)

    report["readyForReview"] = not missing and report["manifest"]["valid"] and report["hasSourceDirectory"]
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["readyForReview"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
