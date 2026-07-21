# Loop 03 — Systematic constraints applied

## User feedback

1. No Japanese-flag-like red sun / rising sun  
2. Robin chest scroll ugly — fix must be **systematic prop rules**, not Robin-only overfit  

## System changes

- New: `references/content-safety-visual.md`  
- Updated: prompt-compiler, SKILL hard rules 12 & 14  
- Template: no red sun; props hand/hip or omit  

## Delivery

`assets/v3/` via `image_edit` from v2 (identity preserved where possible):

| Asset | Flag-sun | Props |
|-------|----------|--------|
| Nami | removed | staff in hands OK |
| Robin | none | chest scroll removed |
| Hancock | removed (was worst offender) | none floating |
| Perona | removed | parasol held OK |

## Residual risk

Imagine may reintroduce sun discs on future gens if prompt omits the ban — always inject series-constraints.
