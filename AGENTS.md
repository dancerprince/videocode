# Project Rules — AI Video Editing Studio

- **Lyrics & Captions Always Behind Subject (MANDATORY):** See [.agents/rules/lyrics-behind-subject.md](.agents/rules/lyrics-behind-subject.md). Always segment the subject into a foreground alpha cutout and place lyrics, captions, and kinetic typography **behind** the subject (between background and foreground cutout) in every edit.
- **Google Drive Raw Footage Source:** Raw footage is hosted in Google Drive folder [`RAW footage`](https://drive.google.com/drive/folders/1yLWtpiCtJud5Ohdn2C71Mg4EkGETDIpZ) (ID: `1yLWtpiCtJud5Ohdn2C71Mg4EkGETDIpZ`). Always run `python3 scripts/sync_drive.py` before processing a new edit to pull the latest raw clips/photos into `RAW footage/` (bypasses GitHub's 100 MB file limit).
- **Workspace Structure:** Keep raw inputs in `RAW footage/`, style references in `Reference/`, and final `.mp4` renders in `export/`. Never mix reference clips into the user's timeline.
- **Verify Before Export:** Always inspect rendered frames (contact sheet) and confirm audio peak/sync before pushing to `export/`.
