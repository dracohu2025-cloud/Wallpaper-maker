# Current operating rules（现行探索方向 · 2026-08-22）

| Field | Value |
|-------|--------|
| **Status** | `CURRENT` — 权威现行规则 |
| **Updated** | 2026-08-22（UTC+8） |
| **Source of truth** | 本文 + `user-preferences.md` + `franchise-pool.yaml` |
| **History** | `takeaways-log.md`（时间线）；`creative-prompts-baseline.md`（2026-07-21 冻结形状，已被部分 superseded） |

> Agent / 协作者：写 Creative prompts 前先读本文。冲突时以 **更新的 stamp** 与用户最新口头确认为准。

---

## 1. 产品主粮

| 项 | 现行 |
|----|------|
| Provider | ChatGPT · **GPT-Image-2** 短中文模板 |
| 视觉轨 | **风格炼金术**（多介质 A+B+C × 大 IP）为主；**半写实日漫**可入串 |
| Photoreal | **降权**；仅用户点名时独立出包（易丢原作识别） |
| 交付 | `experiment.yaml` + `templates/*.txt` + `DELIVERY.md` + **聊天内全文粘贴** |
| 比例 | 默认 **9:16**；**N 张独立图，禁止 collage** |
| 操作手册 | `style-alchemy-playbook.md` |

**不要默认加：**「动漫同人插画」「清凉」「性感/暴露」空词；服装写具体剪裁（短袖/露肩/短裙短裤/轻薄面料）。

---

## 2. 常驻 IP（Resident 11 · 每包全覆盖）

默认 Creative / 炼金包 = **11 条模板 = 11 部各 1**：

1. ONE PIECE  
2. NARUTO  
3. BLEACH  
4. Sailor Moon  
5. Demon Slayer  
6. Fate  
7. Jujutsu Kaisen  
8. Sword Art Online  
9. **胆大党 / Dandadan**（每包必含）  
10. **一拳超人**（每包必含）  
11. **葬送的芙莉莲**（每包必含；已撤出美型降权）

白名单仍见 `franchise-pool.yaml`。默认不用：进击 / 电锯人 / 我推的孩子；常驻外（鲁鲁修/间谍/EVA…）仅点名。

---

## 3. 人物与性别

### 3.1 总原则

- **一条 prompt = 一部作品**
- **同作男女混搭** + **主要关键角色优先**（除非下表例外）
- Named pool：**群像可达 10**；更 Smart 的默认是 **`pool size = image count`**（8 图 → 8 人，一人一张）
- 服装 **性别分支**：女＝短袖/露肩/短裙短裤轻薄 + 苗条长腿 + 美颜块；男＝原作装挺拔，勿套女角话术
- 文案可用 `cast～` / `boys & girls～`；美战可用 `girls～`
- 幼态敏感角：`明确成年` / `明确成年再演绎`

### 3.2 IP 例外

| IP | 规则 |
|----|------|
| **美少女战士** | **全女**；不混地场卫 |
| **鬼灭之刃** | 默认 **8 人 = 8 图**：男仅 **嘴平伊之助**；女 7 = **胡蝶忍、甘露寺蜜璃**（核心勿挤掉）+ 祢豆子、香奈乎、珠世、堕姬、产屋敷彼方。祢豆子/香奈乎/彼方须成年再演绎；堕姬＝成人艺妓态。点名柱男混搭时再临时加男 |
| **咒术回战** | 女槽用 **冥冥**；**禁用家入硝子** |

### 3.3 必写块

1. 原作 likeness 锁定句  
2. 女槽：韩系女神感 + 牛奶肌 + 纤细苗条大长腿  
3. 原作标志装轮廓/主色/配件（可夏日剪裁，非路人装、非擦边）  
4. `姿态：random pick one gesture from {…}`（SFW；禁色情姿）  
5. 文字约束（无字）+ 安全约束  

---

## 4. 风格探索

- 每帖风格串建议 **2–5 味介质**；国风写具体工艺名（勿空词「中国风」）
- **Anti-convergence：** 读 `anti-convergence-recent.yaml`；近包主题/风格勿复读
- 峰值语法（水墨+北斋+浮世绘+极繁+剪纸等）≤ 少数锚点，不作探索包主菜
- 可选轴：`impact-explore`、`2.5D/3D`（toon/手办/UE5/纸雕/黏土…）— 用户点名时用

---

## 5. 关键路径速查

| 文档 | 用途 |
|------|------|
| `user-preferences.md` | 硬偏好全文 |
| `franchise-pool.yaml` | 白名单 + resident_roster + key_cast |
| `style-alchemy-playbook.md` | 炼金公式与姿态池 |
| `takeaways-log.md` | 时间戳结论 |
| `prompt_guide.md` | 根目录写作规范 |
| `anti-convergence-recent.yaml` | 近期勿用主题/风格 |

**Canonical recent packs：**  
`brainstorm/2026-08-21-brainstorm-style-alchemy-r19/`（常驻 11）·  
`brainstorm/2026-08-22-brainstorm-style-alchemy-demonslayer-r1/`（鬼灭 8=8）
