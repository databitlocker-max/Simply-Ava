# Simply Ava — reel hosting & workflow

This public repo hosts Simply Ava's finished reels so the posting tools can publish them by URL.

- `reels/Ava_<YYYY-MM-DD>_<slug>_FINAL.mp4` — finished reels (watermark cropped, 1080x1920, 30 fps, -14 LUFS). Public URL:
  `https://raw.githubusercontent.com/databitlocker-max/Simply-Ava/main/reels/<file>`
- `reels/<same name>_cover.jpg` — cover image.
- `schedule.json` — the YouTube schedule that Zapier reads every day at 05:30 IST.
- `brand/` — Ava_Look_Sheet_v3.png, Ava_Face_Anchor_v3.png (attach both to every Gemini prompt), Ava_voice_F_sunny.mp3 (voice reference; never attach to Gemini).
- `tools/ava_voice.py` — F Sunny voice recipe.

## Posting (owner's plan, 2 Jan 2027)
This section replaces any older posting instruction, including "schedule all three networks in Metricool" in a saved task prompt.

1. Only after the owner approves a reel: commit the video and cover to `reels/`.
2. **YouTube = Zapier.** Add one entry to the `youtube` list in `schedule.json`: date (YYYY-MM-DD, IST), time_ist, channel, status "approved", video, cover, title (under 100 characters, ends #Shorts, not used before on the channel), description, tags. Zapier uploads it, adds the AI label and makes it public. NEVER add YouTube to a Metricool post for Ava: the reel would go up twice.
3. **Facebook and Instagram = Metricool** brand "Simply Ava" (blogId 8747930, timezone Asia/Calcutta), one post with providers facebook and instagram only. instagramData.isAiGenerated=true. Facebook's AI label can't be set there: tell the owner. Metricool Free allows about 20 posts a month, counted per network. Facebook moves to Buffer once a channel slot is free.
4. ONE reel per day on each network, normally 05:30 IST. Keep the next 7 days filled.
5. If anything fails, give the owner a basic table: Page | Network | Reel | Due (IST) | What went wrong | Fix.

## Rules
- Only commit a reel after the owner has approved it.
- Every caption ends with "✨ AI-generated character". No links in YouTube titles or descriptions.
- Never change Ava's locked look, voice or rules (see LOCK.md in the SimplyAva Claude project).
