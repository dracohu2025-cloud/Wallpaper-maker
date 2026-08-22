---
name: aigc-creative-pipeline
description: >
  GPT-Image-2 prompt-template brainstorming lab for X/Twitter-style AIGC posts.
  Primary deliverable: packs of short, copy-paste prompt templates that explore
  new combinations of style, IP/subject, world, composition, clothing, photoreal vs
  fantasy—optimized for ChatGPT GPT-Image-2, not local image gen. Also supports
  optional metrics backfill from posted X URLs and gene leaderboard learning.
  Use when the user runs /aigc-creative-pipeline, asks for prompt templates,
  style/IP brainstorms, assemble templates, exploration packs, or creative pipeline
  without requiring Grok Imagine generation.
---

# AIGC Creative Pipeline (Prompt Brainstorm Lab)

## Primary product (default)

**Deliver GPT-Image-2-ready prompt template packs** for systematic creative exploration.

User runs generation on **ChatGPT web (GPT-Image-2)** using the short templates.
This agent does **not** need to generate final pixels for a successful delivery.

Load **`references/brainstorm-mode.md`** for the full protocol.

### Why primary

- User-validated quality: short Chinese templates × GPT-Image-2  
- Local Imagine cannot match that bar without huge dialect cost  
- Browser automation of ChatGPT is optional/fragile — not required  

### One brainstorm delivery (done when)

- [ ] `experiments/YYYY-MM-DD-<slug>/experiment.yaml`  
- [ ] `templates/01….txt` … (default Creative/alchemy = **11**; single-IP OK)  
- [ ] `DELIVERY.md` with all templates + ChatGPT usage notes  
- [ ] Full templates pasted **in chat** (user can copy without opening files)  
- [ ] Clear **anti-convergence** (what we refuse to repeat this round)  
- [ ] Gene axes: what is locked vs explored  

## Secondary (only if user asks)

| Mode | When |
|------|------|
| Grok Imagine gen | User explicitly wants local pixels / draft |
| Metrics ingest | User posts URL after ChatGPT gen |
| Visual closed loop on local assets | User supplies images or Imagine drafts |

Do **not** default to Imagine generation.

## Hard rules

1. **Default provider target: GPT-Image-2 (ChatGPT).** Templates optimized for short stacks.  
2. **Primary output = templates**, not images.  
3. **Always paste every template in the chat reply.**  
4. **Anti-convergence:** each pack must explore combinations outside recent hit grammars
   (edo-print, haute assemble, etc.) unless user asks for a conservative album.  
5. **Single-variable preference** when doing scientific A/B; multi-axis OK if labeled
   `control: multi` / pure brainstorm.  
6. **No auto-publish.**  
7. **No virality promises.**  
8. **Aspect default 9:16** unless stated.  
9. **Four independent images language** when pack is an assemble set
   (「生成N张独立图，不要拼接」).  
10. **Adult people only** when depicting persons; non-sexualized default.  
    **Prefer famous Japanese anime IP characters** whenever a template has people
    — default **resident roster 11** in `franchise-pool.yaml` (includes
    **胆大党 / 一拳超人 / 葬送的芙莉莲**; every Creative pack covers all 11).
    **Same-IP mixed gender + main-cast priority**; **pool size ≈ image count**.
    Exceptions: Sailor Moon female-only; Demon Slayer default = Inosuke + 7
    females (see `CURRENT-RULES.md`). Clothing gender-aware. East Asian aesthetic
    default. No generic OCs unless asked. Label `ip_trademark` on IP packs.
    **Canon likeness lock:** every named IP person template must say the character
    must match their look in the original anime (发型/发色/五官气质/标志特征可辨),
    not a generic face with only the name attached.
    **Female beauty detail:** for female slots, include
    `韩系女神感，高亮牛奶肌，detailed skin texture & pores & moles，眼睛大而清透` +
    `身材：纤细苗条，大长腿，比例修长，腰肢纤细`
    without overriding canon hair/eye color or signature traits.
11. **No national-flag red sun / rising-sun symbolism.**  
12. **Props systematic:** hand/hip or omit — never floating chest stickers.  
13. **IP risk label** when using third-party IP.  
14. Optional Imagine path still must use long dialect + series bible (see
    `prompt-compiler.md`) — never short stack alone on Imagine.

## Directory layout

```text
# Also: root prompt_guide.md , experiments/INDEX.md

experiments/
  _meta/                 # prefs, media-used, leaderboard, visual-refs
  brainstorm/YYYY-MM-DD-<slug>/
    experiment.yaml
    DELIVERY.md
    templates/01-….txt
  runs/YYYY-MM-DD-<slug>/   # optional local Imagine/audit
```

## Brainstorm steps (default path)

### 0. Intent

| User intent | Action |
|-------------|--------|
| 开一轮探索 / brainstorm / 新风格 | Brainstorm pack |
| 续 album / 保守 | Reuse proven formula, only swap subject |
| 回填数据 | Metrics only |
| 本地出图 / Imagine | Secondary path (ask confirm) |

### 1. Design pack

1. Read `brainstorm-mode.md`, `genes.md`, `winning-formulas.md`,
   `experiments/_meta/anti-convergence-recent.yaml` if present.  
2. Choose **exploration axis** (style / IP / world / photoreal / clothing / …).  
3. Write `experiment.yaml`: hypothesis, locked, varied, anti_convergence.  
4. Draft templates spanning the axis — **default Creative/alchemy = 11**
   (one per resident IP). Tight assemble may still be 4–8 if user asks.  

### 2. Write files + chat

1. Save each template under `templates/`.  
2. Write `DELIVERY.md`.  
3. **Paste all templates in the user message.**  
4. Suggest how to run in ChatGPT (one template per gen, or batch instruction).  

### 3. Optional learn

If user returns post URL or subjective ranking:

1. Update metrics / leaderboard  
2. Append successful grammars to proven list; failed to avoid list  
3. Propose next pack’s axis  

## Assemble pattern (4 subjects, one style)

One shared style block + four character fills, still as **four separate template files**
or one file with four `人物：` variants. Prefer separate files for lineage.

## Done criteria (brainstorm)

A complete run needs templates + DELIVERY + chat paste — **not** assets/.
