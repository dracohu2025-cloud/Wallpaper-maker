# 2026-07-13-edo-op-assemble-smoke

First live run of **aigc-creative-pipeline** with Grok Imagine.

| Field | Value |
|-------|--------|
| Formula | `edo-ukiyo-e-assemble` |
| IP | ONE PIECE (Nami, Robin, Hancock, Perona) |
| Provider | grok-imagine |
| Ratio | 9:16 (720×1280) |
| Status | exported; **lineage fixed 17:08** (filename↔character audited) |

## Layout

- `experiment.yaml` — hypothesis & locked genes
- `ideas/` — four IdeaSpecs
- `prompts/` — generation prompts + short template
- `assets/` — four posters
- `curation.yaml` — draft favorites (please re-score)
- `export/caption.md` + `export/manifest.json`
- `metrics/` — pre-publish placeholder; add `post-24h.json` after posting

## Lineage fix (2026-07-13)

Parallel `image_gen` outputs were copied assuming session `1.jpg…4.jpg` == call order.
Visual audit found a 3-way swap:

| Wrong name | Actual subject | Fixed name |
|------------|----------------|------------|
| edo-02-robin | Perona | edo-04-perona |
| edo-03-hancock | Nico Robin | edo-02-robin |
| edo-04-perona | Boa Hancock | edo-03-hancock |
| edo-01-nami | Nami | (unchanged) |

Skill now requires sequential fall-through or post-batch identity audit.

## Next

1. Open assets and set real scores / reject any weak slot.
2. If publishing: post manually, then paste URL for metrics ingest.
3. Optional next experiment: same slots × **Cel** style A/B (single variable: style).

