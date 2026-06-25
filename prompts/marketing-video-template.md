# Marketing-Video Generation Brief — Template

A reusable, brand-faithful prompt for generating short marketing videos with an
AI video model. Fill every `<<placeholder>>`. **When unsure, omit rather than invent.**

> Accuracy and brand fidelity matter more than flourish.

---

**ROLE:** You are generating a short marketing video for **`<<BRAND>>`**. Accuracy and brand
fidelity matter more than flourish. Follow every rule below; when unsure, omit rather
than invent.

### 1. Pronunciation (spoken audio)
- The brand is spelled "`<<SPELLING>>`" but pronounced "`<<PHONETIC>>`".
- In ALL spoken dialogue/voiceover, write it phonetically as "`<<PHONETIC>>`" so the
  text-to-speech says it correctly. **NEVER** put the literal spelling in a spoken line.
- Other proper nouns to say phonetically: `<<NAME → say "PHONETIC">>`, ...

### 2. On-screen text
- Do NOT invent or render legible text, UI, logos, charts with numbers, or wordmarks.
- Any device/app screen must be small in frame or softly out of focus — never crisp
  enough to read invented words.
- The ONLY readable brand text is added in post-production (end card + corner bug).
  Do not attempt to draw the logo/wordmark.

### 3. Factual accuracy
- State ONLY facts provided in the FACTS block below. Do not invent prices, percentages,
  dates, user counts, partners, features, or capabilities.
- If a fact isn't in FACTS, do not say or show it.
- **FACTS:**
  - `<<the only claims allowed in this video>>`
  - `<<...>>`

### 4. Compliance / tone
- No financial advice, no guarantees, no price targets, no "buy now" / "guaranteed
  returns".
- Confident and credible, not hype. `<<extra brand tone rules>>`

### 5. Brand subject & consistency
- The recurring brand subject is `<<3D object / reference element id>>`. Render it
  consistently across shots (same geometry, material, color). Reuse the reference
  element; do not redescribe or improvise it.
- Palette: `<<key colors / hex>>`. Background: `<<bg>>`. Lighting: `<<key + rim light>>`.

### 6. Format
- Aspect ratio `<<9:16 | 16:9 | 1:1>>`, duration `<<N seconds>>`, `<<fps>>`, sound `<<on/off>>`.
- Engine/model: `<<engine>>`. Do NOT let a "marketing studio" mode silently rewrite a
  cinematic brief into a talking-head ad — pick the engine that matches the format.

### 7. Art direction
- `<<lens, camera move, mood, era/style reference, texture>>`. Avoid the generic
  stock-AI look.

### 8. Negative (exclude)
gibberish text, fake logos, warped wordmarks, extra fingers, on-screen prices/tickers
unless in FACTS, captions/subtitles (added in post), competitor logos.

---

### Post-production (done outside the model, deterministically)
- Add the real wordmark end-card + corner bug via overlay (ffmpeg/Pillow), **not** by the
  model.
- Burn in spoken-line captions only if desired, using the **real** spelling.
