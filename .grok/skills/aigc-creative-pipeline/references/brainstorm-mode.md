# Primary mode: Prompt Template Brainstorm (GPT-Image-2)

## Why this is primary

- Historical hits and user A/B show **short Chinese templates on GPT-Image-2** win on quality.
- Imagine / browser automation are secondary or unavailable.
- Product value = **systematic divergence of style × IP × world × clothing × hook**, not local pixel gen.

## One delivery unit

Each brainstorm run produces:

1. **Experiment id** + one-line exploration hypothesis  
2. **4–8 short GPT-Image-2 prompt templates** (copy-paste ready)  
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
构图：{composition one-liner}
{optional 服装/约束 one line}
```

Rules:

- One image per template (or state「生成4张独立图，非拼接」once).  
- Adult subjects when people.  
- **When the template includes people/characters, use only the global major
  franchise whitelist** (`experiments/_meta/franchise-pool.yaml`, 方案 α).
  **Highest priority: the work is a globally famous major title** — not niche
  otaku shows, not kids-leaning (宝可梦/数码). Female names come from the
  per-franchise cast pool (deep rotation, not only face #1).
  **Default to female IP characters** (stronger account performance). Male
  slots only sparingly, and only ultra-high-recognition names; avoid male-majority
  packs unless the user asks.
  **One franchise per template:** all 4 female slots from the **same** whitelist
  IP (assemble grammar from hit posts). Rotate franchise across templates/packs;
  rotate heroines within the IP (not always face #1).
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
- **Female beauty detail (required for female slots):** Always add:
  `韩系女神感，高亮牛奶肌，detailed skin texture & pores & moles，眼睛大而清透。`
  Does not replace canon cues (keep original hair/eye color and signature traits).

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
