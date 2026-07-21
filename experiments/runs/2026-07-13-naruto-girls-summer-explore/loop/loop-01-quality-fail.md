# Loop 01 fail — user + agent agreement

## Agent re-read of assets/01–04

| # | Issues |
|---|--------|
| Sakura | Semi-3D/photoreal CGI vibe; stock “lifestyle photo” energy; not key-visual grade |
| Hinata | Flat soft shoujo; heavy bokeh orbs; different face/paint system than Sakura |
| Ino | Mid commercial fashion; boardwalk stock; third render dialect |
| Temari | Flatter anime + reverse pose; fourth dialect; field vs resort worlds |

## Root causes

1. Prompts described scenes differently without a **byte-identical series style bible**.  
2. Imagine drifted each call toward different attractors (CGI / shoujo / fashion stock).  
3. “Soft summer cinematic” was too vague — under-specified for Imagine vs GPT-Image-2 short stacks.  
4. Aesthetic bar not enforced (beauty of face, fabric, composition, polish).

## Fix (v2)

- Inject **identical** SERIES_STYLE_BIBLE into every prompt  
- Lock one render medium: **premium 2D anime key-visual** (not photoreal, not rough sketch)  
- Lock one world: **golden-hour seaside resort promenade** micro-variants only  
- Lock camera: three-quarter, head-to-mid-thigh, facing camera, same lens feel  
- Dramatically denser aesthetic language for faces, fabric, light  
- Short template stays short for X; generation prompts must be long  
