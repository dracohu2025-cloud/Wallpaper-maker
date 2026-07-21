# Loop 02 — After hit-matching prompts + optional ref polish

## Method used (agent closed loop)

1. Download public hit media from @DracoVibeCoding top edo/assemble posts  
2. Vision-read hits vs our Imagine outputs  
3. Score gap dimensions; if high → rewrite dialect  
4. Sequential regenerate + identity check  
5. Optional: `image_edit` with hit image as style reference  

## Loop 01 → Loop 02 changes

| Dimension | Loop01 HQ-v1 | Loop02 v2 hit-match | Residual gap |
|-----------|--------------|---------------------|--------------|
| Paper world | Bright poster + white mat | Full-bleed aged kraft edges | Low |
| BG lexicon | Simple sky | Red sun + great wave + sakura | Low–Med |
| Canon DNA | Geisha-OC drift | Staff/tattoo/coat/empress DNA | Low–Med |
| Print wash | Clean modern line | Softer woodblock wash | Med |
| Textile density | Medium | Improved; hit still denser | Med |
| Face premium | Good | Better; hit still slightly sharper | Med |
| Resolution | 720×1280 | 720×1280 | Tool ceiling vs hits ~941×1672 |

## Identity audit v2

| Asset | Character | OK? |
|-------|-----------|-----|
| `assets/v2/edo-01-nami.jpg` | Nami (staff, tattoo, orange hair) | yes |
| `assets/v2/edo-02-robin.jpg` | Robin (black hair, teal eyes, purple coat, scroll) | yes |
| `assets/v2/edo-03-hancock.jpg` | Hancock (black hair, red royal dress, snake hairpin) | yes |
| `assets/v2/edo-04-perona.jpg` | Perona (pink twins, ghosts, parasol) | yes |
| `assets/v2/edo-01-nami-v2b-refstyle.jpg` | Nami polish via hit ref | yes (agent review) |

## Verdict

- **Gap vs GPT-Image-2 edo hits: reduced from High → Medium.**  
- Dialect `imagine-hq-v2-hit-match` is the new Imagine default for edo-assemble.  
- Not claiming automatic parity: residual face/textile/resolution polish remains.  
- Stop auto-loop here unless user requests Loop 03 (more edit passes or different formula).

## Recommended next (human or agent)

1. User blind rank: hit Nami vs v2 Nami vs v2b polish  
2. If still short: 1–2 more `image_edit` micro-passes (hands, fabric density only)  
3. Production path until Imagine equals hits: keep GPT-Image-2 for ship; Imagine for draft/explore  
