# Experiments index

## ★ 现行规则（2026-08-22）

| Doc | Role |
|-----|------|
| **[`_meta/CURRENT-RULES.md`](_meta/CURRENT-RULES.md)** | **现行探索方向总览（先读）** |
| [`_meta/style-alchemy-playbook.md`](_meta/style-alchemy-playbook.md) | 炼金公式 / 姿态池 |
| [`_meta/user-preferences.md`](_meta/user-preferences.md) | 硬偏好全文 |
| [`_meta/franchise-pool.yaml`](_meta/franchise-pool.yaml) | 常驻 11 + key_cast |

## ★ 风格炼金术（账号实测主粮 · 2026-08）

| Doc | Role |
|-----|------|
| [`_meta/style-alchemy-playbook.md`](_meta/style-alchemy-playbook.md) | 从你自己的 prompt + impressions 反推操作法 |

## ★ Takeaways log (timestamped)

| Doc | Role |
|-----|------|
| [`_meta/takeaways-log.md`](_meta/takeaways-log.md) | **时间线 takeaways**（UTC+8，append-only） |
| [`_meta/2026-07-21-daily-post-analysis.md`](_meta/2026-07-21-daily-post-analysis.md) | 单日发帖证据全文 |
| [`_meta/user-preferences.md`](_meta/user-preferences.md) | 现行硬偏好 |

## ★ Creative prompts baseline (v1 · 2026-07-21)

| | |
|--|--|
| Spec | [`_meta/creative-prompts-baseline.md`](_meta/creative-prompts-baseline.md) |
| Canonical pack | [`brainstorm/2026-07-20-brainstorm-assemble-r25/`](brainstorm/2026-07-20-brainstorm-assemble-r25/) |
| Shape | 8 templates × 8 images × 8 same-IP heroines · GPT-Image-2 · style innovation |

Treat **r25 + baseline.md** as the freeze point. Older packs are evolution history.

### Photoreal track (from 2026-07-21 · **independent explore since 2026-07-22**)

> 写实/真人化 **独立出包**，不与 `semi-real-rN` 混装。默认「再出一组」= 半写实。  
> **写实轨主体（2026-07-22 晚）：不强制日漫 IP** — 氛围感美型身材（SFW）开放探索；IP 可选。  
> 研究：[`_meta/research-liyue-ai-photoreal-prompts.md`](_meta/research-liyue-ai-photoreal-prompts.md)、[`_meta/research-nanyuan0412-photoreal-prompts.md`](_meta/research-nanyuan0412-photoreal-prompts.md)、[`_meta/research-adam-photoreal-prompts.md`](_meta/research-adam-photoreal-prompts.md)

| | |
|--|--|
| Analysis | [`_meta/photoreal-hit-analysis.md`](_meta/photoreal-hit-analysis.md) |
| Direction | 半写实高定 / UE5 史诗 / 摄影 IP 肖像 · 著名日漫女角 · 清凉不擦边 |

## Layout

```text
experiments/
├── _meta/                 # shared prefs, leaderboard, media used, refs, BASELINE
├── brainstorm/            # GPT-Image-2 prompt packs (primary)
└── runs/                  # local generation / audit runs (secondary)
```

## `_meta/`

| File | Purpose |
|------|---------|
| **`creative-prompts-baseline.md`** | **Frozen baseline rules + canonical pack pointer** |
| `user-preferences.md` | Durable product prefs (IP, gender, CJK aesthetic, likeness) |
| `franchise-pool.yaml` | 方案 α 白名单 + **常驻 11** (`resident_roster`；含胆大党/一拳/芙莉莲) |
| `anti-convergence-recent.yaml` | Grammars / media to avoid as defaults |
| `media-used.yaml` | Imaging media already explored |
| `gene-leaderboard.yaml` | Proven / promising formulas (cold start) |
| `visual-refs/twitter-hits/` | Saved high-view reference images |

## `brainstorm/` (prompt delivery)

| Pack | Focus |
|------|--------|
| `2026-07-24-brainstorm-photoreal-r9` | 写实：8 新生活介质（猫咖/花市/家居/KTV/游乐园/药妆…）+ IP 轮换（咒术/美战/芙莉莲/Fate）+ OC explore 回归 |
| **`2026-07-20-brainstorm-assemble-r25`** | **★ BASELINE v1** — 8×8 same-IP, craft styles |
| `2026-08-22-brainstorm-style-alchemy-demonslayer-r1` | 鬼灭扩编女池：雾桥 + **无限城** |
| **`2026-08-21-brainstorm-style-alchemy-r19`** | **炼金 r19：常驻 11 全覆盖**（vs r18 新场景；美战全女） |
| `2026-08-21-brainstorm-style-alchemy-r18` | 炼金 r18：常驻 11 首包（胆大党/一拳/芙莉莲入编） |
| **`2026-08-20-brainstorm-style-alchemy-25d3d-r1`** | **2.5D/3D 探索**：toon CGI / 手办 / UE5 / 纸雕 / 黏土 / PBR / 车库套件 / 分层景深 |
| `2026-08-20-brainstorm-style-alchemy-r17` | 炼金 r17：同作男女混合 + 新场景 |
| `2026-08-19-brainstorm-style-alchemy-r16` | 炼金 r16：同作男女混合 + 新场景 |
| `2026-08-19-brainstorm-style-alchemy-r15` | 炼金 r15：同作男女混合主创池 |
| `2026-08-19-brainstorm-style-alchemy-r14` | 炼金 r14：主创池（偏 girls，已被 r15 修正） |
| `2026-08-18-brainstorm-style-alchemy-impact-r1` | 冲击探索 r1：4男4女 + 极端构图 |
| `2026-08-18-brainstorm-style-alchemy-r13` | 炼金 r13：姿态池 + 新场景 |
| `2026-08-17-brainstorm-style-alchemy-r12` | 炼金 r12：姿态池 random pick × 常驻 8 |
| `2026-08-17-brainstorm-style-alchemy-r11` | 炼金 r11：常驻 8 + 固定新姿态 v2 |
| `2026-08-17-brainstorm-style-alchemy-r10` | 炼金 r10：姿态多样 v1 + 常驻 8 |
| `2026-08-15-brainstorm-style-alchemy-r9` | 炼金 r9：常驻 8 全覆盖 |
| `2026-08-15-brainstorm-style-alchemy-r8` | 炼金 r8：国风第 2 刀 + 混 IP |
| `2026-08-15-brainstorm-style-alchemy-r7` | 炼金 r7：中国风强化（青绿/敦煌/景泰蓝/皮影/朱砂/永乐宫…） |
| `2026-08-14-brainstorm-style-alchemy-r6` | 炼金 r6：r5 骨架 + 07/08 换刀剑神域/鲁鲁修 |

| `2026-08-11-brainstorm-style-alchemy-r5` | 炼金 r5：半写实入串+具体剪裁服装+新主题（无「同人插画」/无「清凉」） |
| `2026-08-11-brainstorm-style-alchemy-r4` | 风格炼金+**半写实日漫**入串（非全写实） |
| `2026-08-11-brainstorm-style-alchemy-r3` | 风格炼金双变量 r3（甲板/阵法/雨巷/缘侧/天台/楼梯…） |
| `2026-08-11-brainstorm-style-alchemy-r2` | 风格炼金 **双变量**：风格串×主题钩（塔罗/灯笼/镜/虫眼…） |
| `2026-08-11-brainstorm-style-alchemy-r1` | 风格炼金术主粮 8 配方×大 IP（短骨架二次元） |
| `2026-08-11-brainstorm-photoreal-r5` | 写实：反AI真机感（已降权，仅实验） |
| `2026-07-22-brainstorm-photoreal-r4` | 写实：颜值+身材优先（非 IP · SFW） |
| `2026-07-22-brainstorm-photoreal-r3` | 写实：Adam 情节抓拍+视觉签名（非 IP · SFW） |
| `2026-07-22-brainstorm-photoreal-r2` | 写实氛围 OC（非 IP · 8 氛围×4 · SFW 美型） |
| `2026-07-22-brainstorm-photoreal-r1` | 写实 IP 基线（可选 A/B；李岳+南鸢技法） |
| `2026-07-21-brainstorm-semi-real-r7` | Daily-takeaway pack + X captions (4 main / 2 sec / 2 explore) |
| `2026-07-21-brainstorm-semi-real-r6` | Semi-real S-tier return + new scene media (aquarium/shrine/metro/bamboo…) |
| `2026-07-21-brainstorm-semi-real-r5` | Semi-real + 美型 IP rotate (no AOT/CSM) + cooler canon + body block |
| `2026-07-21-brainstorm-semi-real-r2` … `r4` | Semi-real track iterations |
| `2026-07-20-brainstorm-assemble-r23` … `r24` | 8×8 expand + style innovation |
| `2026-07-16` … `r22` assemble | Same-IP (4-slot era → 8-slot) |
| `2026-07-15` whitelist / stylized | Franchise whitelist + non-photo rebalance |
| `2026-07-14` medium-fusion r* | Early photography-medium exploration |
| `2026-07-13` style/ip spectrum | Earliest brainstorm packs |

Each pack typically contains: `experiment.yaml`, `DELIVERY.md`, `templates/*.txt`.

## `runs/` (local assets)

| Run | Notes |
|-----|--------|
| `2026-07-13-edo-op-assemble-smoke` | First Imagine smoke (edo OP) |
| `2026-07-13-edo-op-imagine-hq` | Imagine HQ + v2/v3 (no flag-sun, prop rules) |
| `2026-07-13-naruto-girls-summer-explore` | Summer explore + series-bible v2 |

See root `prompt_guide.md` for how to write new templates.
