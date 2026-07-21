# Creative Prompts Baseline

| Field | Value |
|-------|--------|
| **Status** | `BASELINE` (frozen reference) |
| **Frozen at** | 2026-07-21 |
| **Canonical pack** | `experiments/brainstorm/2026-07-20-brainstorm-assemble-r25/` |
| **Provider** | ChatGPT · **GPT-Image-2** |
| **Spec docs** | `prompt_guide.md`, `user-preferences.md`, `franchise-pool.yaml` |

> This baseline is the agreed “good enough / current product shape” for  
> brainstorm prompt packs. Later packs may innovate, but regressions against  
> these rules should be intentional and documented.

---

## 1. What counts as a baseline pack

A conforming creative-prompt pack delivers:

| Item | Baseline rule |
|------|----------------|
| Location | `experiments/brainstorm/YYYY-MM-DD-<slug>/` |
| Files | `experiment.yaml` + `DELIVERY.md` + `templates/0N-*.txt` |
| Templates per pack | **8** (default) |
| Images per template | **8 independent 9:16** (not a collage) |
| Characters per template | **8 females, all from one franchise** |
| Language | Short **Chinese** templates optimized for GPT-Image-2 |
| Hook phrase | **Do not** require `X girls, assemble~` inside the image prompt |

---

## 2. Hard product rules (baseline)

### 2.1 Franchise whitelist

- Only IPs in `experiments/_meta/franchise-pool.yaml` (**方案 α**, 26 titles).
- **Highest priority:** the work is a globally famous major anime.
- **Out by default:** kids-leaning (宝可梦/数码), niche otaku shows, **我的英雄学院** (user risk flag), scheme-B titles unless named.

### 2.2 Cast structure

- **One franchise per prompt** (same-IP set of 8).
- Deep rotation inside the franchise (not only face #1).
- Prefer East Asian aesthetic reads; bold cool clothing OK, **non-sexualized**.
- Age-sensitive roles: `明确成年` / `明确成年再演绎`.

### 2.3 Required prompt lines (every person template)

1. **Canon likeness lock**  
   `人物形象须与其在原作动漫中的形象高度一致，关键发型/发色/五官气质/标志特征清晰可辨，避免换成认不出的路人脸。`
2. **Female beauty block**  
   `女性角色细节：韩系女神感，高亮牛奶肌，detailed skin texture & pores & moles，眼睛大而清透。`
3. Per character: **2–4 identity cues**.
4. Constraints: no national-flag / rising-sun symbolism; props hand/hip; no long readable text.

### 2.4 Style / medium exploration

- **Medium / craft first** — avoid “plain anime illustration + new backdrop” only.
- **Style innovation:** each pack should open **new** media not used in the last few packs (`anti-convergence-recent.yaml`).
- Do **not** recycle the same small craft set every time (historical anti-pattern: embroidery / gongbi / hologram / tarot / papercut).
- Proven hit grammars (ukiyo-e / haute / worm-eye) are optional spice, **not** mandatory every pack (≤2 if used).
- Photoreal street packs alone are **not** the baseline product shape.

### 2.5 Delivery path

- Primary: copy-paste templates → ChatGPT GPT-Image-2.
- Secondary: local Imagine runs under `experiments/runs/` (optional).

---

## 3. Canonical baseline artifact: r25

**Path:** `experiments/brainstorm/2026-07-20-brainstorm-assemble-r25/`

| # | Franchise | Style (r25) |
|---|-----------|-------------|
| 01 | ONE PIECE | soft pastel |
| 02 | NARUTO | sōsaku-hanga |
| 03 | BLEACH | photogram |
| 04 | Demon Slayer | tsuishu carved lacquer |
| 05 | Jujutsu Kaisen | anaglyph 3D |
| 06 | Frieren | bone china transferware |
| 07 | Fullmetal Alchemist | blind letterpress emboss |
| 08 | Sailor Moon | chalk pastel on black paper |

This pack embodies the baseline **shape** (8×8 same-IP + likeness + beauty + non-repeating craft).  
Earlier packs (r15–r24, medium-fusion, whitelist) are **history / evolution**, not the freeze point.

---

## 4. Evolution context (how we got here)

| Phase | Learning |
|-------|----------|
| Early medium-fusion | Photography containers; style diversity high, hit grammar weak |
| Female-first without depth | Same faces over-concentrated |
| Global whitelist (α) | Drop niche + 我英; major IPs only |
| Same-IP assemble | One franchise per post matches historical hits |
| Drop assemble English phrase | Low value for generation quality |
| Non-photo rebalance | Hits were stylized, not only street photo |
| Style anti-convergence | Force new media each pack |
| **8×8 expand** | Default 8 images / 8 heroines per template |

---

## 5. How to use this baseline

**Reproduce baseline quality**

1. Read `prompt_guide.md` + this file.  
2. Copy any `templates/*.txt` from **r25** (or a newer pack that still obeys §2).  
3. Paste into ChatGPT with GPT-Image-2.

**Create a post-baseline pack**

1. Obey §2 hard rules.  
2. Pick 8 franchises from the whitelist; 8 heroines each.  
3. Pick 8 media **not** on the recent anti-convergence list.  
4. Write `experiment.yaml` with `baseline_ref: creative-prompts-baseline-v1` if compliant.  
5. Update `anti-convergence-recent.yaml` after delivery.

**Changing the baseline**

- Bump version in this file (`v1` → `v2`), update frozen date + canonical pack path.  
- Note the reason in a short “Changelog” section at the bottom.

---

## Changelog

| Version | Date | Notes |
|---------|------|--------|
| **v1** | 2026-07-21 | Initial freeze: r25 shape + rules above |
