# Simply Ava — reel hosting & workflow

This public repo hosts Simply Ava's finished reels so Metricool can publish them by URL.

- `reels/Ava_<YYYY-MM-DD>_<slug>_FINAL.mp4` — finished reels (watermark cropped, 1080x1920, 30 fps, -14 LUFS). Public URL:
  `https://raw.githubusercontent.com/databitlocker-max/Simply-Ava/main/reels/<file>`
- `reels/<same name>_cover.jpg` — cover image.
- `brand/` — Ava_Look_Sheet_v3.png, Ava_Face_Anchor_v3.png (attach both to every Gemini prompt), Ava_voice_F_sunny.mp3 (voice reference; never attach to Gemini).
- `tools/ava_voice.py` — F Sunny voice recipe.

## Rules
- Only commit a reel after the owner has approved it.
- Schedule via Metricool brand "Simply Ava" (blogId 8747930, timezone Asia/Calcutta): Facebook REEL + YouTube short.
  ONE reel per day, posted at 10:00 IST (8:30 pm Pacific the evening before; Metricool's best slot for Facebook, strong for YouTube). Never two reels on the same date. Schedule one combined post to Facebook, YouTube and Instagram.
  Always: Facebook AI label (state it to the owner, set in-app if Metricool cannot), YouTube isAiGeneratedContent=true, madeForKids=false, category PEOPLE_BLOGS.
- Never change Ava's locked look, voice or rules (see LOCK.md in the SimplyAva Claude project).
