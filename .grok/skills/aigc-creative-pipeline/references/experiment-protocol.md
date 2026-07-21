# Experiment protocol

## Goal

Isolate causal creative factors. One clear hypothesis per experiment folder.

## Single-variable default

| Experiment type | Lock | Vary |
|-----------------|------|------|
| IP test | style, composition, series, hook | subject |
| Style / container test | subject slots, composition | style (+ container if tied) |
| Composition test | subject, style | composition |
| Hook / series test | visual genes | series_mechanic or participation_hook |
| Album | entire winning formula | subject slots or minor palette |

If the user insists on multi-variable changes, label the experiment
`control: multi` and **do not** claim clean causal results.

## Sample sizes

| Stage | Arms | Images | When |
|-------|------|--------|------|
| Smoke | 1 | 4 | Template sanity |
| A/B | 2 | 4+4=8 | Main comparison |
| Expand | 1 winner | 4×N slots | IP portability |
| Publish | 1 | 4 selected | Real distribution data |

**Confirm with user** before generating more than 8 images.

## Hypothesis template

```text
If we {change gene X to value B}
while keeping {locked set}
then {metric} will {direction}
because {mechanism}.
```

Example:

```text
If we change style from fashion-poster to edo-ukiyo-e
while keeping OP four-girl assemble + 9:16 + open prompt
then Views and Bookmarks will rise
because contrast(container) rises while familiarity stays.
```

## Stopping rules

- Smoke fails QC (unreadable, wrong ratio intent, severe anatomy) → fix compile; do not publish.
- A/B local curation: if one arm has 0 publish_ready≥4, do not post loser arm.
- After publish: wait for agreed window (default 24h) before leaderboard update.
- Decayed: same formula median views drop sharply vs last 2 posts → force container change next.

## Naming

```text
experiments/YYYY-MM-DD-<slug>/
slug examples:
  edo-vs-cel-op-girls
  assemble-naruto-album-03
  selfie-v4-angle-ab
```

## Branching

From a favorite asset or idea:

- New experiment folder (do not overwrite parent).
- `experiment.yaml` fields: `parent_experiment`, `parent_idea`, `parent_asset`.
- Lock all but the one dimension user wants to change.
