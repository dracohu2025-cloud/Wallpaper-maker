# Providers

## MVP default: Grok Imagine

| Item | Value |
|------|--------|
| Provider id | `grok-imagine` |
| Tools | `image_gen`, `image_edit` |
| Text-to-image | yes |
| Image-to-image | yes (`image_edit`) |
| Batch n parameter | no — call once per image |
| Aspect ratios | pass `aspect_ratio` (use `9:16` for X vertical) |
| Cancel / poll job API | n/a (sync tool calls) |
| Cost control | confirm before >8 images |

### When to use image_gen vs image_edit

| Situation | Tool |
|-----------|------|
| New slot / new character from text | `image_gen` |
| Keep identity; change pose/style detail | `image_edit` + base asset path |
| A/B pure style with same brief | Prefer separate `image_gen` prompts |

### Output handling

- Tool returns a saved image path under the session/workspace.
- Copy or reference into `experiments/<id>/assets/` and record path in manifest.
- Do not claim files are published anywhere.

## Explicitly out of scope for default runs

Do **not** call unless user overrides this experiment:

- Jimeng / Doubao image routers
- Nano Banana / Gemini image
- MiniMax image
- OpenAI GPT Image API

If overridden, set `provider` in `experiment.yaml` and document divergence in notes.
Still keep the same IdeaSpec → prompt → asset → metrics lineage.

## Future multi-provider (not implemented in skill logic)

Shared conceptual contract for later app alignment:

```text
capabilities()
compile(idea) -> prompt + aspect_ratio + refs
generate(request) -> asset_path + metadata
```
