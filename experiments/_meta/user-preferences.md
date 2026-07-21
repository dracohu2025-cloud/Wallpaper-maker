# Durable user preferences (Wallpaper-maker / aigc-creative-pipeline)

> **Baseline v1 (2026-07-21):** rules below are frozen with  
> `creative-prompts-baseline.md` and pack **r25**.

- **Person templates → global major anime whitelist only (方案 α):** When a
  prompt template includes people, pick characters **only** from
  `experiments/_meta/franchise-pool.yaml` (confirmed S+A global hits).
  **Highest priority = the work itself is a globally famous major title.**
  Do **not** pull from niche / mid-tier otaku shows, kids-leaning IPs
  (宝可梦、数码宝贝), or scheme-B titles unless the user explicitly names them.
  Avoid generic OCs unless the user asks or the axis is non-IP.
- **Gender skew for performance:** Account data is stronger on **female** characters.
  Default person slots to **female IP casts**. Include **at most a minority** of
  male characters, and only when they are **extremely high-recognition** (e.g.
  路飞/鸣人/五条级流量位). Do not build male-majority packs unless the user asks.
- **One franchise per prompt:** Each person template should be **one Japanese
  anime only** (same-IP set). Default **8 independent 9:16 images = 8 heroines**
  of that IP (user 2026-07-20). Do **not** require “X girls, assemble~” in the
  image prompt. Across packs rotate franchise; within a template use **8
  different heroines** (deep pool, not only face #1).
- **Female cast diversity (within franchise):** Do not always use face #1
  (娜美/约尔/芙莉莲…). Rotate multiple famous females inside the chosen work.
- **East Asian aesthetic for audience (中日韩粉丝画像):** Prefer characters and
  visual reads that fit **East Asian beauty aesthetics** popular with CJK fans
  (东亚面孔/发型/妆感气质：精致五官、常见日韩系发色与造型、动漫东亚女主感).
  Prefer JP anime IPs whose leads already read as East Asian; deprioritize packs
  centered on strongly Western/European-coded looks unless the user asks.
  When styling 清凉/时尚 clothing, keep CJK fashion-readable (日韩街头、清冷妆、
  盐系/甜酷等), not generic Western catalog models.
- **Canon likeness lock:** For any named anime IP character, every prompt template
  must include an explicit line such as:
  `人物形象须与其在原作动漫中的形象高度一致，关键发型/发色/五官气质/标志特征清晰可辨，避免换成认不出的路人脸。`
  Do not rely only on the name; add 2–4 identity cues AND the likeness lock sentence.
- **Female beauty detail block (required for female person templates):** When slots
  are female characters (IP or otherwise), add a short beauty/skin line, e.g.:
  `韩系女神感，高亮牛奶肌，detailed skin texture & pores & moles，眼睛大而清透。`
  Keep non-sexualized; do not override canon hair/eye color or signature traits.
- **Provider target for production quality:** GPT-Image-2 via ChatGPT short templates.
- **Primary delivery:** Prompt-template brainstorm packs, not local Imagine gen.
- **Style exploration must be aggressive:** do not default to “anime illustration +
  new theme,” and do **not** recycle the same craft set (embroidery / gongbi /
  hologram / tarot / papercut) every pack. Each pack: **≥4/8 styles unused in
  last 3 packs**; proven hits (ukiyo-e / haute / worm-eye) **≤2 per pack**.
  Push true medium/style novelty (LEGO, bronze, thermal, pop, Bauhaus, riso,
  cloisonné, Dunhuang mural, VHS, fashion croquis, etc.).
- **No red sun / rising-sun / national-flag symbolism** in default templates.
- **Cool summer clothing OK; non-sexualized.**
- **Props:** hand-held or hip-worn, never floating on chest.
