# Primary mode: Prompt Template Brainstorm (GPT-Image-2)

## Why this is primary

- Historical hits and user A/B show **short Chinese templates on GPT-Image-2** win on quality.
- Imagine / browser automation are secondary or unavailable.
- Product value = **systematic divergence of style × IP × world × clothing × hook**, not local pixel gen.

## One delivery unit

Each brainstorm run produces:

1. **Experiment id** + one-line exploration hypothesis  
2. Short GPT-Image-2 prompt templates (default alchemy **11**; single-IP 1–2 OK)  
3. Each template is a **new combination** (avoid collapsing to last hit grammar)  
4. **Locked vs varied genes** table (what we explore this round)  
5. **Anti-convergence list** (styles explicitly NOT reused from recent hits)  
6. Optional: suggested X caption hooks  
7. Optional: user pastes results later for metrics → leaderboard  

## Template shape (GPT-Image-2 optimized)

Keep short. User’s proven form:

```text
比例：9:16
风格：{style stack / medium}
人物/主体：{IP名 + 2–4识别特征}
人物形象须与其在原作动漫中的形象高度一致，关键发型/发色/五官气质/标志特征清晰可辨，避免换成认不出的路人脸。
女性角色细节：韩系女神感，高亮牛奶肌，detailed skin texture & pores & moles，眼睛大而清透。
身材：纤细苗条，大长腿，比例修长，腰肢纤细。
构图：{composition one-liner}
{optional 服装/约束 one line}
```

Rules:

- One image per template (or state「生成4张独立图，非拼接」once).  
- Adult subjects when people.  
- **When the template includes people/characters, use only the global major
  franchise whitelist** (`experiments/_meta/franchise-pool.yaml`, 方案 α).
  **Highest priority: the work is a globally famous major title** — not niche
  otaku shows, not kids-leaning (宝可梦/数码).
  **Default roster = resident 11** (OP / NARUTO / BLEACH / Sailor Moon /
  Demon Slayer / Fate / JJK / SAO / **胆大党** / **一拳超人** / **芙莉莲**).
  Default Creative pack = **11 templates, one per resident** (full coverage).
  **Same-IP mixed gender + main-cast first**; **Smart: pool size = image count**
  (8 images → 8 names, one each). Ensemble may list up to 10 when needed.
  Exceptions: **Sailor Moon = female_only**; **Demon Slayer default** =
  伊之助 only male + 7 females (忍/蜜璃 core + 祢豆子/香奈乎/珠世/堕姬/彼方).
  JJK: prefer 冥冥, exclude 家入硝子. See `CURRENT-RULES.md`.
  **One franchise per template.**
  **East Asian aesthetic (中日韩受众):** Prefer characters/reads that fit East
  Asian beauty aesthetics (东亚面孔与日韩系造型气质). Prefer IPs that already
  read East Asian; avoid Western/European-coded centers as default. Fashion/
  beauty direction should feel CJK-fan native (日韩街头、清冷/甜酷妆感等).
  Original characters only when the user asks, or the axis is explicitly
  “non-IP / original / product / architecture / landscape-only”.  
- Non-sexualized unless user asks within policy.  
- No national-flag red sun / rising-sun symbolism.  
- Props: hand/hip or none (systematic).  
- Always flag `ip_trademark` risk when using third-party IP.
- **Canon likeness lock (required for named IP people):** Include a fixed constraint
  line in every person template, e.g.
  `人物形象须与其在原作动漫中的形象高度一致，关键发型/发色/五官气质/标志特征清晰可辨，避免换成认不出的路人脸。`
  Also list 2–4 identity cues per character. Style/medium experiments must not
  erase recognizability.
- **Female-beauty IP filter:** Prefer 美型 franchises; **default-avoid** 进击的巨人 /
  电锯人 / 我推的孩子 (and similar) unless user names them. **芙莉莲 is resident
  again (2026-08-20)** — do not deprioritize. See `franchise-pool.yaml`
  `deprioritize_for_female_beauty` / `prefer_for_female_beauty` / `resident_roster`.
- **Canon costume + lightly cooler (required for IP people):** Keep signature
  silhouette/colors/accessories/makeup so the character is recognizable; allow
  **slightly cooler summer styling** (shorter hem, light off-shoulder, sheer-light
  fabric) without edge/porn or full modern streetwear swap. Use:
  `服装：以原作标志性服饰为基底（保留轮廓、主色与标志配件，妆容经典，一眼可认出），稍微清凉夏日写真化（略短裙/露肩/轻薄面料，领口克制）；不要现代路人装；非色情非擦边。`
- **Female beauty + body (required for female slots):** Always add:
  `韩系女神感，高亮牛奶肌，detailed skin texture & pores & moles，眼睛大而清透。`
  `身材：纤细苗条，大长腿，比例修长，腰肢纤细。`
  Slim long-legged proportions are a hard user preference. Does not replace canon
  hair/eye/outfit cues.

## Divergence engine

Each round pick **1 primary axis** to stress-test (or 2 if labeled multi):

| Axis | Examples |
|------|----------|
| **medium / craft (priority)** | 换**成像介质**，勿只换插画皮：大画幅/湿版摄影、热成像、乐高微缩摄影、古典油画、石刻浮雕、刺绣、全息包装箔、复印zine、冰雕实拍感、青铜雕塑、卫星遥感、双曝光、tilt-shift… |
| style | 仅在 medium 已定后叠加造型语言 |
| IP / subject | 任意知名日本动漫 IP（有人物默认 IP） |
| world | 与 medium 碰撞的场景 |
| composition / clothing / container | 大胆清凉可，非色情 |

**Critical anti-pattern:** 全是「日漫插画 + 不同主题」→ 惊喜不足。  
每包至少 **一半** 模板应为 **非默认插画介质**（摄影工艺 / 雕塑 / 传感器成像 / 材料工艺 / 印刷工艺）。

**Anti-convergence:** last N hit grammars **and last pack media**; introduce media outside that list.

## Output location

```text
experiments/brainstorm/YYYY-MM-DD-<slug>/
  experiment.yaml          # hypothesis, axes, anti-convergence
  templates/
    01-....txt
    02-....txt
    ...
  DELIVERY.md              # human-facing pack: all templates + how to use in ChatGPT
```

Local Imagine/audit runs (optional) go under `experiments/runs/`.  
Shared prefs: `experiments/_meta/`. Project prompt rules: root `prompt_guide.md`.

No image generation required for a complete delivery.

## ChatGPT usage note (for user)

Paste one template per message (or one message with「按下列模板各生成1张独立9:16图」+ numbered templates). Provider: GPT-Image-2 on ChatGPT web.
