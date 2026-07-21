# Prompt compiler (IdeaSpec → provider dialects)

## Principles

1. **Default generation provider in this skill:** Grok Imagine (`image_gen` / `image_edit`).
2. **Two outputs every time:**
   - **Short template** (audience / X caption / participation hook) — always paste in chat.
   - **Provider-native generation prompt** — longer, dialect-specific.
3. **Aspect ratio** via tool `aspect_ratio` (default `9:16`).
4. **One subject per image.** Never a 2×2 collage unless user forces it.
5. Adult characters only; non-sexualized default for public packages.
6. Historical proven short Chinese templates were optimized for **GPT-Image-2**.
   On Imagine, **never** ship short stacks alone as the generation prompt — expand
   aggressively (series bible + aesthetic bar + medium locks). Short stacks are for X.
7. **Four-image sets require a byte-identical SERIES_STYLE_BIBLE** pasted into every
   slot prompt (medium, lighting, camera, world, color grade, quality bar). Only
   character/outfit micro-lines may change. Without this, Imagine drifts across
   photoreal / shoujo / stock-fashion dialects and looks inconsistent + weak.
8. **Aesthetic bar must be explicit:** “anime movie key visual / VN cover, strikingly
   beautiful, collectible” + forbid photoreal CGI when the series is 2D illustration.

## Dialects

### A) `gpt-image-2-short` (historical winner dialect)

Use when user generates on GPT-Image-2 (manual or future API):

```text
比例：9:16
风格：江户风日式版画 + 和风古画 + 动漫同人插画
人物：{具体角色 + 可选识别点}
构图：竖版单人海报，独立成图非拼接
```

Keep short. That model thrives on compact style stacks.

### B) `imagine-hq-v2-hit-match` (default for Grok Imagine quality race)

Goal: close the gap with GPT-Image-2 **edo-assemble hits** (not invent a new style).

Also load **`content-safety-visual.md`** (flag symbolism + prop silhouette rules).

Learned from visual audit of @DracoVibeCoding hits vs weak Imagine runs:

| Must match | Avoid |
|------------|--------|
| Full-bleed **aged brown washi** antique sheet | White gallery mat / clean modern poster |
| BG stack: **Great Wave + clouds + optional sakura** (no flag-sun) | Empty gradient only; **red disc + rays / rising sun** |
| **Canon costume DNA** then woodblock overpaint | Generic court geisha OC + IP hair only |
| Soft sumi wash, paper-stained muted pigments | Glossy 3D / pure vector sticker flat |
| Dense carved textile | Sparse cute sticker motifs |
| Clean silhouette; props hand/hip or none | Floating chest props, sticker scrolls |

**Structure:**

1. Subject first + 3–5 canon cues (tattoo, staff, headband, coat, etc.)  
2. Costume hybrid: keep IP silhouette DNA → Edo textile density  
3. BG recipe: Hokusai wave + soft clouds + optional sakura + kraft aging — **no red sun / rising-sun rays / national flag emblems**  
4. Props: 0–1; hand-held or hip-worn only; never free-float on chest (systematic for all characters)  
5. Finish: woodblock on paper, not digital poster  
6. Guards: single adult, no collage, no big title text  

**Optional polish:** `image_edit` with (base asset + hit ref image) to raise textile/paper density while keeping identity — **still enforce no flag-sun and prop rules**.

### B0) `imagine-hq-v1` (legacy)

Long museum prose without forced hit BG stack — superseded by v2 for edo-assemble.

### C) Hybrid export

- Caption always uses **short template** (hook).
- Disk:
  - `prompts/template-short.txt`
  - `prompts/<slot>.txt` = Imagine-HQ (or GPT dialect if that provider)
  - optional `prompts/series-bible.txt`

## Compile algorithm

1. Read locked genes + slot character.
2. Write short template for chat + `template-short.txt`.
3. If provider is `grok-imagine`, compile `imagine-hq-v1` long prompt (not the short template alone).
4. Expand `{character}` fully in generation prompts.
5. Avoid critical on-image typography.

## QC checklist

- [ ] Filename character matches visual identity  
- [ ] Single adult subject  
- [ ] 9:16 vertical  
- [ ] Style matches locked gene (print vs cel vs photo)  
- [ ] Hands/limbs acceptable  
- [ ] Not a collage  
- [ ] No hinomaru / rising-sun / flag-like red disc+rays  
- [ ] No isolated floating torso props (hand/hip only or omit)  
- [ ] Short template printed in user chat  

## Honest quality note

Imagine-HQ dialect **raises** floor vs naive short-keyword paste on Imagine.
Matching or beating GPT-Image-2 is **empirical** — judge side-by-side and with
post metrics; do not claim automatic superiority.
