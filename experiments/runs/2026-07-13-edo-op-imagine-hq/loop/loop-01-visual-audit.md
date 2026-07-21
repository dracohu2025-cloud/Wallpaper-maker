# Loop 01 — Visual audit (agent self-review)

Date: 2026-07-13  
Refs: `experiments/_meta/visual-refs/twitter-hits/`  
Ours: `experiments/2026-07-13-edo-op-imagine-hq/assets/` (imagine-hq-v1)

## Reference hits (GPT-Image-2 era)

| File | What works |
|------|------------|
| `edo-naruto-01.jpg` (Sakura) | Full-bleed aged kraft paper; red sun; Hokusai waves; sakura; **canon silhouette** (ninja top, headband) re-rendered as woodblock; soft ink wash; over-shoulder pose; cohesive monochrome paper atmosphere |
| `edo-op-01.jpg` (Nami) | Same paper grammar; red sun + great wave + cherry + cliffs; **canon Nami DNA** (orange hair, shoulder tattoo, climatact staff, hybrid print fashion not full formal kimono); dense carved textile; painterly not vector-flat |
| `assemble-op-01.jpg` | Different container (fashion poster) — high polish, semi-real; useful for “premium finish” only, not for edo dialect |

## Our HQ-v1 gaps (too large → continue loop)

| Dimension | Hits | Our HQ-v1 | Gap |
|-----------|------|-----------|-----|
| Paper world | Entire image is aged print sheet | Bright poster + white mat border | High |
| Background lexicon | Red sun + great wave + sakura stack | Simpler sky/waves/clouds | High |
| Character fidelity | Instant IP read via **canon outfit cues** | Generic elegant kimono OC with IP hair | High |
| Render finish | Soft woodblock wash + grain | Clean modern anime line / flatter | Medium-High |
| Color harmony | Muted paper-stained palette | Higher chroma modern palette | Medium |
| Pose drama | Over-shoulder / staff hero | Static fashion stand | Medium |
| Resolution feel | ~941×1672 | 720×1280 | Medium (tool limit) |

**Verdict:** Gap too large on **paper immersion + canon hybrid costume + background stack**.  
**Loop-01 action:** rewrite dialect → `imagine-hq-v2-hit-match`; regenerate 4 slots; re-audit.

## Prompt strategy v2 (match hits, not invent geisha)

1. Explicit: “Japanese ukiyo-e woodblock on **aged brown washi**, full bleed, antique print sheet”
2. Background recipe fixed: **large red sun + Great Wave foam + cherry blossoms + soft clouds**
3. Character: “clearly {name} from ONE PIECE” + **retain signature costume DNA**, then *overpaint* with woodblock patterns (not full formal court kimono unless character-fitting)
4. Finish: “soft sumi ink wash, carved textile density, muted pigments stained into paper, not glossy modern digital poster, not pure white background”
5. Avoid: white gallery frame, cute all-over orange fruit stickers, random live snake unless subtle
6. Still: single adult character, no collage, no big English title text
