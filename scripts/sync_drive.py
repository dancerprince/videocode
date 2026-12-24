#!/usr/bin/env python3
"""Sync raw footage from the connected Google Drive folder into RAW footage/.

Uses the pre-authenticated `gdrive` CLI. Handles duplicate filenames safely
by appending a short Drive ID suffix and caches downloaded file IDs locally
in `RAW footage/.drive_sync_state.json` so repeated runs are fast.

Usage:
    python3 scripts/sync_drive.py              # Download new files to RAW footage/
    python3 scripts/sync_drive.py --dry-run    # List files without downloading
    python3 scripts/sync_drive.py --force      # Re-download all files
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

DEFAULT_FOLDER_ID = os.environ.get("GDRIVE_RAW_FOLDER_ID", "1yLWtpiCtJud5Ohdn2C71Mg4EkGETDIpZ")
REPO_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = REPO_ROOT / "RAW footage"
STATE_FILE = RAW_DIR / ".drive_sync_state.json"


def run_gdrive(args: list[str], capture: bool = True) -> subprocess.CompletedProcess:
    cmd = ["gdrive", *args]
    return subprocess.run(cmd, check=True, text=True, capture_output=capture)


def list_drive_files(folder_id: str) -> list[dict]:
    res = run_gdrive(["readonly", "ls", folder_id, "--max", "0", "--json"])
    data = json.loads(res.stdout or "[]")
    if isinstance(data, dict):
        data = data.get("files", data.get("items", []))
    # Skip nested folders (keep actual media/assets)
    return [
        f for f in data
        if f.get("mimeType") != "application/vnd.google-apps.folder"
    ]


def load_state() -> dict[str, str]:
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text())
        except json.JSONDecodeError:
            return {}
    return {}


def save_state(state: dict[str, str]) -> None:
    STATE_FILE.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n")


def safe_filename(name: str, file_id: str, used_names: set[str]) -> str:
    clean = name.replace("/", "_").replace("\\", "_").strip() or file_id
    if clean not in used_names:
        used_names.add(clean)
        return clean
    stem, ext = os.path.splitext(clean)
    candidate = f"{stem}_{file_id[:6]}{ext}"
    used_names.add(candidate)
    return candidate


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync Google Drive RAW footage folder locally.")
    parser.add_argument("--folder-id", default=DEFAULT_FOLDER_ID, help="Google Drive folder ID")
    parser.add_argument("--dry-run", action="store_true", help="List files without downloading")
    parser.add_argument("--force", action="store_true", help="Re-download already synced files")
    args = parser.parse_args()

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    state = load_state()

    try:
        files = list_drive_files(args.folder_id)
    except subprocess.CalledProcessError as exc:
        print(f"ERROR: failed to list Google Drive folder {args.folder_id}: {exc.stderr or exc}", file=sys.stderr)
        return 1

    print(f"Found {len(files)} file(s) in Google Drive folder {args.folder_id}:")
    used_names: set[str] = set()
    downloaded = 0
    skipped = 0

    for f in files:
        fid = f.get("id", "")
        raw_name = f.get("name", fid)
        mime = f.get("mimeType", "")
        size = f.get("size", "")
        local_name = safe_filename(raw_name, fid, used_names)
        dest = RAW_DIR / local_name

        if not args.force and state.get(fid) == local_name and dest.exists():
            print(f"  [skip] {local_name} ({mime}, already synced)")
            skipped += 1
            continue

        if args.dry_run:
            print(f"  [would download] {local_name} (id={fid}, size={size}, type={mime})")
            continue

        print(f"  [downloading] {local_name} (id={fid}, size={size}) ...")
        try:
            run_gdrive(["readonly", "download", fid, "-o", str(dest)], capture=False)
            state[fid] = local_name
            downloaded += 1
        except subprocess.CalledProcessError as exc:
            print(f"  [FAILED] {local_name}: {exc}", file=sys.stderr)

    if not args.dry_run:
        save_state(state)
        print(f"Done: {downloaded} downloaded, {skipped} skipped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
