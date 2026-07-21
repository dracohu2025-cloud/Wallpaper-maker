# Winning formulas (cold start)

Derived from @DracoVibeCoding public high-view AIGC image posts (Views snapshot ~2026-07).
Use as **priors**, not guarantees. Prefer formulas marked proven after leaderboard updates.

## formula: assemble-fashion-poster

| Field | Value |
|-------|--------|
| `formula_id` | `assemble-fashion-poster` |
| Status cold-start | `proven` |
| Peak signal | ~288K–339K views (May 31 assemble wave) |
| subject | Strong-IP female cast slots (4) |
| style | Semi-real anime haute couture / magazine poster |
| composition | 9:16 full body, slight low angle, A-stance, wink + finger-heart variants OK |
| series | Four independent posters, one character each |
| hook | “X girls, assemble~” + open prompt |
| Lock for conservative runs | series_mechanic, composition aspect, participation_hook |
| Vary | subject IP or character list |

## formula: edo-ukiyo-e-assemble

| Field | Value |
|-------|--------|
| `formula_id` | `edo-ukiyo-e-assemble` |
| Status cold-start | `proven` |
| Peak signal | ~600K views (Naruto Girls Edo print) |
| subject | Same assemble slots |
| style | Edo ukiyo-e + Japanese classical painting + anime doujin illustration |
| composition | 9:16 portrait poster set of 4 |
| series | album#N character swaps |
| hook | Short template: 比例 + 风格关键词 + 人物{slot} |
| Note | Best single upgrade from fashion-poster via **container/style only** |

## formula: iphone-selfie-series

| Field | Value |
|-------|--------|
| `formula_id` | `iphone-selfie-series` |
| Status cold-start | `promising` |
| Peak signal | ~67K–130K views |
| subject | Original adult “neighbor girl” OC (careful: age must be adult 18+) |
| style | iPhone 16 Pro front camera portrait mode photo-real |
| composition | Extreme facial close-up; random slight pitch |
| series | 第二弹 / 第三弹 prompt micro-edits |
| hook | “交作业” + full prompt |
| Utility | High save intent; weaker pure IP familiarity |

## formula: worm-eye-giant-poster

| Field | Value |
|-------|--------|
| `formula_id` | `worm-eye-giant-poster` |
| Status cold-start | `promising` |
| Peak signal | ~223K views |
| subject | IP characters |
| style | Semi-real anime + UE5-like environment |
| composition | Worm-eye, towering perspective, giant scale vs world |
| series | Four characters |
| hook | Prompt in thread; optional quote of reference |

## formula: emoji-expression-control

| Field | Value |
|-------|--------|
| `formula_id` | `emoji-expression-control` |
| Status cold-start | `promising` (high views, low likes) |
| Peak signal | ~77K views / low like rate |
| Use | Method experiment; Utility/Conversation more than Appreciation |
| series | Same face template; emoji as single variable |

## Weak / unproven as default virality path

Treat as **exploratory** unless leaderboard later promotes:

- Hearthstone / card containers (low views)
- Brand collab posters (mid views, risk)
- Keyword tutorial charts (utility, not assemble reach)
- Cel / stained-glass long engineering prompts (early; short observation window)
- Cold IP without assemble mechanic

## Album continuation rule

When user asks for album#N:

1. Copy parent `formula_id` and locked genes.
2. Only swap `subject` slots (or one agreed gene).
3. Quote parent post idea in caption if they will publish as sequel.
