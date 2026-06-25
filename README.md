# Free AI Prompts — from [@ty.prompts.ai](https://www.tiktok.com/@ty.prompts.ai)

The exact prompts I use, free for you to copy. Saw one on my TikTok? It's here. 👇

---

## 🎬 Brand-Faithful Marketing-Video Prompt

The prompt for generating short marketing videos with an AI video model **without**
fake logos, made-up facts, or that generic stock-AI look. Copy it, fill in every
`<<placeholder>>`, and paste it into your video model.

> Rule of thumb: **when unsure, omit rather than invent.**

```text
ROLE: You are generating a short marketing video for <<BRAND>>. Accuracy and brand
fidelity matter more than flourish. Follow every rule below; when unsure, omit rather
than invent.

1. PRONUNCIATION (spoken audio):
   - The brand is spelled "<<SPELLING>>" but pronounced "<<PHONETIC>>".
   - In ALL spoken dialogue/voiceover, write it phonetically as "<<PHONETIC>>" so the
     text-to-speech says it correctly. NEVER put the literal spelling in a spoken line.
   - Other proper nouns to say phonetically: <<NAME -> say "PHONETIC">>, ...

2. ON-SCREEN TEXT:
   - Do NOT invent or render legible text, UI, logos, charts with numbers, or wordmarks.
   - Any device/app screen must be small in frame or softly out of focus — never crisp
     enough to read invented words.
   - The ONLY readable brand text is added in post-production (end card + corner bug).
     Do not attempt to draw the logo/wordmark.

3. FACTUAL ACCURACY:
   - State ONLY facts provided in the FACTS block below. Do not invent prices, percentages,
     dates, user counts, partners, features, or capabilities.
   - If a fact isn't in FACTS, do not say or show it.
   - FACTS:
     - <<the only claims allowed in this video>>
     - <<...>>

4. COMPLIANCE / TONE:
   - No financial advice, no guarantees, no price targets, no "buy now" / "guaranteed
     returns".
   - Confident and credible, not hype. <<extra brand tone rules>>

5. BRAND SUBJECT & CONSISTENCY:
   - The recurring brand subject is <<3D object / reference element id>>. Render it
     consistently across shots (same geometry, material, color). Reuse the reference
     element; do not redescribe or improvise it.
   - Palette: <<key colors / hex>>. Background: <<bg>>. Lighting: <<key + rim light>>.

6. FORMAT:
   - Aspect ratio <<9:16 | 16:9 | 1:1>>, duration <<N seconds>>, <<fps>>, sound <<on/off>>.
   - Engine/model: <<engine>>. Do NOT let a "marketing studio" mode silently rewrite a
     cinematic brief into a talking-head ad — pick the engine that matches the format.

7. ART DIRECTION:
   - <<lens, camera move, mood, era/style reference, texture>>. Avoid the generic
     stock-AI look.

8. NEGATIVE (exclude): gibberish text, fake logos, warped wordmarks, extra fingers,
   on-screen prices/tickers unless in FACTS, captions/subtitles (added in post),
   competitor logos.

POST-PRODUCTION (done outside the model, deterministically):
   - Add the real wordmark end-card + corner bug via overlay (ffmpeg/Pillow), not by the
     model.
   - Burn in spoken-line captions only if desired, using the REAL spelling.
```

### How to use it
1. Replace every `<<placeholder>>` with your details. Delete any line you can't fill — **don't invent.**
2. Keep the **FACTS** block tight: those are the *only* claims the video may state or show.
3. Let the model handle the visuals; add the **real logo / wordmark / captions in post** (an ffmpeg or Pillow overlay), not inside the model — that's how you avoid warped logos and gibberish text.

---

## 📄 Also here
- [`prompts/marketing-video-template.md`](./prompts/marketing-video-template.md) — the same prompt as a clean Markdown file.

## More
- 🎥 TikTok: **[@ty.prompts.ai](https://www.tiktok.com/@ty.prompts.ai)** — new AI tools + prompts that make/save you money and time
- 🌐 [tyblackard.com](https://tyblackard.com)

**Free to use — no attribution required.** A follow is always appreciated. ⭐ the repo if it helped!
