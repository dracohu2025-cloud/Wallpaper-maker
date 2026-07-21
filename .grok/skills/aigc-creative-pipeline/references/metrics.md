# Metrics and closed loop

## Dimensions (never collapse to one score)

| Dimension | Proxies | Notes |
|-----------|---------|--------|
| **Reach** | Public Views; Analytics impressions if provided | Primary distribution signal |
| **Appreciation** | Likes, reposts | Aesthetic agreement |
| **Utility** | Bookmarks | Prompt/template save intent—often critical on this account |
| **Conversation** | Replies, quotes | Hooks / questions |

Local pre-publish scores (1–5): `surprise`, `share_desire`, `series_potential`, `publish_ready`.

## Thresholds (working defaults)

Use public **Views** when impressions unavailable.

| Label | Heuristic |
|-------|-----------|
| Outlier hit | Views ≥ 200K |
| Strong | Views ≥ 50K |
| Solid | Views ≥ 20K |
| Baseline | Views ≥ 5K |
| Weak | Views < 5K after 48h (and not brand-new) |

Adjust for follower growth over time; store absolute numbers + date.

## Status on gene leaderboard

| Status | Rule of thumb |
|--------|----------------|
| `proven` | ≥2 posts, median Views ≥ 50K or one ≥200K with album success |
| `promising` | 1 strong post or consistent 20K+ |
| `decayed` | Same formula last 2 posts both &lt; 50% of formula median |
| `failed` | ≥2 posts, median Views &lt; 5K and low bookmarks |

## post-24h.json shape

```json
{
  "post_url": "https://x.com/DracoVibeCoding/status/...",
  "post_id": "...",
  "fetched_at": "2026-07-13T12:00:00+08:00",
  "window": "24h",
  "metrics": {
    "views": 0,
    "likes": 0,
    "reposts": 0,
    "replies": 0,
    "bookmarks": 0,
    "quotes": 0
  },
  "formula_id": "edo-ukiyo-e-assemble",
  "experiment_id": "2026-07-13-edo-vs-cel-op-girls",
  "arm_id": "edo",
  "notes": ""
}
```

## Leaderboard update procedure

1. Read `experiments/_meta/gene-leaderboard.yaml`.
2. Find or create `formula_id` entry.
3. Append post metrics reference; recompute medians.
4. Recompute `status` with rules above.
5. Write next-experiment recommendation into chat + optional
   `experiments/_meta/next-suggestions.md`.

## Ingest sources

| Source | Method |
|--------|--------|
| Post URL | X thread/fetch or keyword tools → public metrics |
| User paste | Accept numbers into JSON |
| Analytics CSV | User-provided; map impressions → Reach field `impressions` |

Never invent metrics. If fetch fails, ask user to paste numbers.
