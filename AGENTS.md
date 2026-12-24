# Project Rules — AI Video Editing Studio

- **Lyrics & Captions Always Behind Subject (MANDATORY):** See [.agents/rules/lyrics-behind-subject.md](.agents/rules/lyrics-behind-subject.md). Always segment the subject into a foreground alpha cutout and place lyrics, captions, and kinetic typography **behind** the subject (between background and foreground cutout) in every edit.
- **Workspace Structure:** Keep raw inputs in `RAW footage/`, style references in `Reference/`, and final `.mp4` renders in `export/`. Never mix reference clips into the user's timeline.
- **Verify Before Export:** Always inspect rendered frames (contact sheet) and confirm audio peak/sync before pushing to `export/`.
