---
description: Always composite lyrics, captions, and kinetic typography behind the main subject (foreground cutout) in all video edits.
trigger: always_on
---

# Rule: Lyrics & Captions Always Behind the Subject

For **every** video, reel, lyric edit, or motion-graphic render created in this workspace:

1. **Mandatory Depth Layering Order (back to front):**
   1. **Background layer** — graded original photo or video frame (with Ken Burns/camera motion).
   2. **Behind-subject VFX** — atmospheric glow, light streaks, subtle depth haze, drifting particles.
   3. **Lyrics / captions / kinetic typography** — styled to match `Reference/`, glowing and depth-animated.
   4. **Foreground subject cutout** — clean person/subject segmentation matte placed **in front of** the text so words naturally pass behind the subject's head, hair, shoulders, or body.
   5. **Global finishing pass** — very subtle unified film grain, soft vignette, gentle color cohesion, and audio-synced fades.

2. **Subject Masking Requirements:**
   - Generate a clean alpha matte for every shot (photos and video frames) using a segmentation/matting tool (e.g., `rembg`, MediaPipe Selfie Segmentation, OpenCV/ONNX matting, or SAM) before compositing.
   - Feather edges slightly (`1–3 px` Gaussian feather / subtle alpha erosion) and color-match the cutout to the background so there are no harsh halos or mismatched brightness.
   - If the subject spans the full frame, ensure key words remain **legible** by peeking clearly from behind the shoulders, head, or silhouette — never bury essential lyrics completely behind the subject.

3. **Verification Before Export:**
   - Always generate a contact sheet of rendered frames and visually confirm:
     - Zero lyrics/captions accidentally rendered on top of the subject's face or torso.
     - Natural edge blending around hair, shoulders, and clothing.
     - Clean timing sync against the spoken/sung audio track.
   - If any frame places text in front of the subject, fix the mask/layer order and re-render before exporting to `export/`.
