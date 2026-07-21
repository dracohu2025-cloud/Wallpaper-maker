# Content genes

Modular vocabulary for IdeaSpec. Keep names stable; put free text in `details`.

## Six visual genes

| Gene | Meaning | High-ROI examples (historical) |
|------|---------|--------------------------------|
| `subject` | Who/what | Naruto / ONE PIECE / BLEACH female casts; original adult characters |
| `world` | Setting era/place | Leaf Village, Grand Line, fashion studio, subway, abstract void |
| `style` | Rendering language | Edo ukiyo-e + Japanese painting; haute couture poster; semi-real anime; iPhone selfie photo |
| `composition` | Camera & crop | 9:16 full-body poster; worm-eye; extreme facial close-up; A-stance fashion |
| `material_light` | Surface & light | Ink wash, cel shading, cream skin PBR, gold foil, frosted glass |
| `container` | Format frame | Four-image set, magazine cover, album series, card frame, keyword chart |

## Four distribution mechanics

| Gene | Meaning | High-ROI examples |
|------|---------|-------------------|
| `familiarity` | Known IP/symbols | Flagship shonen female lineups |
| `contrast` | Familiar subject in unexpected container | Anime cast × Edo print; anime × live selfie |
| `series_mechanic` | Repeatable slot swap | Character slots 1–4; album#N; emoji A/B |
| `participation_hook` | Why engage/save | Open prompt template; which do you prefer; emoji control demo |

## IdeaSpec gene object shape

```json
{
  "name": "short label",
  "details": "concrete directive for compiler"
}
```

## Divergence (when not pure A/B)

Default board (optional exploratory mode):

- 4 **conservative**: lock proven mechanics; swap subject/color only
- 5 **adjacent**: change 1–2 visual genes
- 3 **exploratory**: recombine freely; mark `support: weak`

## Locking rules

- Locked paths must be identical across arms (string equality on `name` + `details`).
- Branch/album: new idea ids; record `branch_parent` in experiment.yaml.
- Never silently drop a locked gene when compiling prompts.
