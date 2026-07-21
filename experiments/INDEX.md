# Experiments index

## ★ Creative prompts baseline (v1 · 2026-07-21)

| | |
|--|--|
| Spec | [`_meta/creative-prompts-baseline.md`](_meta/creative-prompts-baseline.md) |
| Canonical pack | [`brainstorm/2026-07-20-brainstorm-assemble-r25/`](brainstorm/2026-07-20-brainstorm-assemble-r25/) |
| Shape | 8 templates × 8 images × 8 same-IP heroines · GPT-Image-2 · style innovation |

Treat **r25 + baseline.md** as the freeze point. Older packs are evolution history.

## Layout

```text
experiments/
├── _meta/                 # shared prefs, leaderboard, media used, refs, BASELINE
├── brainstorm/            # GPT-Image-2 prompt packs (primary)
└── runs/                  # local generation / audit runs (secondary)
```

## `_meta/`

| File | Purpose |
|------|---------|
| **`creative-prompts-baseline.md`** | **Frozen baseline rules + canonical pack pointer** |
| `user-preferences.md` | Durable product prefs (IP, gender, CJK aesthetic, likeness) |
| `franchise-pool.yaml` | Global major-anime whitelist (方案 α) |
| `anti-convergence-recent.yaml` | Grammars / media to avoid as defaults |
| `media-used.yaml` | Imaging media already explored |
| `gene-leaderboard.yaml` | Proven / promising formulas (cold start) |
| `visual-refs/twitter-hits/` | Saved high-view reference images |

## `brainstorm/` (prompt delivery)

| Pack | Focus |
|------|--------|
| **`2026-07-20-brainstorm-assemble-r25`** | **★ BASELINE v1** — 8×8 same-IP, craft styles |
| `2026-07-20-brainstorm-assemble-r23` … `r24` | 8×8 expand + style innovation |
| `2026-07-16` … `r22` assemble | Same-IP (4-slot era → 8-slot) |
| `2026-07-15` whitelist / stylized | Franchise whitelist + non-photo rebalance |
| `2026-07-14` medium-fusion r* | Early photography-medium exploration |
| `2026-07-13` style/ip spectrum | Earliest brainstorm packs |

Each pack typically contains: `experiment.yaml`, `DELIVERY.md`, `templates/*.txt`.

## `runs/` (local assets)

| Run | Notes |
|-----|--------|
| `2026-07-13-edo-op-assemble-smoke` | First Imagine smoke (edo OP) |
| `2026-07-13-edo-op-imagine-hq` | Imagine HQ + v2/v3 (no flag-sun, prop rules) |
| `2026-07-13-naruto-girls-summer-explore` | Summer explore + series-bible v2 |

See root `prompt_guide.md` for how to write new templates.
