# AI Video Editing Workspace

Configured according to the **AI Video Editing Playbook** for automated video editing, VFX/SFX compositing, B-roll timing, captions, and MP4 rendering.

## Workspace Layout

```
.
├── RAW footage/          # Raw videos/photos (synced from Google Drive via scripts/sync_drive.py)
├── Reference/            # Drop 3–5 sample Reels, Shorts, or YouTube videos showing your target edit style
├── export/               # Final rendered .mp4 outputs are saved here
├── scripts/sync_drive.py # Pulls latest files from Google Drive RAW footage folder into RAW footage/
├── .venv/                # Isolated local Python environment for editing dependencies
├── requirements.txt      # Reproducible Python package list
└── LICENSE
```

> **Google Drive RAW footage folder:** https://drive.google.com/drive/folders/1yLWtpiCtJud5Ohdn2C71Mg4EkGETDIpZ  
> Run `python3 scripts/sync_drive.py` before editing to pull new uploads automatically with no 100 MB GitHub file limit.

> Keep raw clips and reference clips separated in their own folders so reference footage is never mixed into your timeline by mistake.

## Installed Tools & Dependencies

**System tools:**
- `ffmpeg` / `ffprobe` — video/audio encoding, decoding, compositing, silence detection, filters, and frame inspection
- `fonts-dejavu-core` & `fonts-liberation` — reliable fonts for captions and text overlays

**Local Python environment (`.venv/`):**
- `moviepy`, `imageio`, `imageio-ffmpeg` — timeline editing, compositing, transitions, and MP4 rendering
- `opencv-python-headless`, `pillow` — frame analysis, smart cropping, overlays, and visual inspection
- `pydub`, `soundfile`, `faster-whisper` — audio cleanup, normalization, SFX mixing, and speech-to-text timestamps
- `numpy`, `scipy`, `matplotlib`, `tqdm` — DSP, motion graphics, and animation support

To activate the local environment manually:
```bash
source .venv/bin/activate
```

To recreate the environment from scratch:
```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Workflow

1. **Add raw media** to `RAW footage/` (clear audio, brief pauses between retakes, high-resolution photos/videos).
2. **Add 3–5 style references** to `Reference/` (matching your target aspect ratio, e.g., 9:16 for Reels/Shorts).
3. **Run the edit prompt** in Antigravity:

   > Edit my video using the files I uploaded inside "RAW footage/" (videos, photos, and assets) and use the videos inside "Reference/" as my editing guide.
   >
   > 1. **Analyze Footage & References:** Inspect all uploaded videos and photos in "RAW footage/" along with the speech/audio track, then study the pacing, transitions, typography, and visual style of my "Reference/" videos.
   > 2. **Match Reference Style:** Edit the video in the exact visual style and energy of the reference videos I provided, keeping everything clean, dynamic, and engaging with zero empty dead space.
   > 3. **Smart Cuts & Timing:** Trim silences, pauses, and retakes cleanly so the pacing stays tight and natural.
   > 4. **Add VFX & SFX:** Add clean VFX (motion graphics, text overlays, and animations matching the reference style) along with subtle, crisp SFX balanced properly below the main voice/audio.
   > 5. **Add Well-Timed B-Roll:** Source or generate relevant B-roll and visual overlays, and align their timing accurately with what is being spoken or shown at each moment.
   > 6. **Verify Sync & Export:** Check that all captions, VFX, B-roll, and SFX hit directly on time without audio/visual delay, preview frames to confirm quality, and export the final MP4 into the "export/" folder.

4. **Polish (optional follow-up):**

   > Review the exported video in "export/". Adjust any animation, B-roll, caption, or SFX timing that feels slightly early or late so everything hits right on the spoken beat, refine [visual tweak], and re-export the updated MP4.
