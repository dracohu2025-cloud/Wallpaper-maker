# Creative pipeline takeaways log

| Field | Value |
|-------|--------|
| **Timezone** | **UTC+8（Asia/Shanghai）** unless noted |
| **Purpose** | 按时间戳整理用户反馈 + 发帖数据 + 产品规则演化 |
| **How to append** | 新结论写在文末；带 `YYYY-MM-DD` 或 `YYYY-MM-DD HH:MM`；标 `source` |
| **Precision** | 有确切会话/文件日期的用日戳；仅知「同日阶段」的用上午/午后；公开 metrics 为**快照**非终值 |
| **Last compiled** | 2026-08-11（UTC+8，回归二次元+风格炼金） |

> **权威冲突时：** 本日志记「何时学到什么」；**现行硬规则**以  
> `user-preferences.md` + `creative-prompts-baseline.md` + `franchise-pool.yaml` 为准。

---

## 现行有效结论速查（截至 2026-07-22）

| 主题 | 结论 | 生效日 |
|------|------|--------|
| Provider | GPT-Image-2 短中文模板 | 既有 |
| 形态 | **11 常驻各 1 模板**；每 IP 内 8×独立 9:16 主创混搭 | **2026-08-20**（原 8×8 女角 07-20） |
| IP 池 | 方案 α；默认 **常驻 11**（含胆大党/一拳/芙莉莲） | **2026-08-20** |
| 性别/主创 | 同作男女混搭；主创优先；群像池 ≤10 | **2026-08-19/20** |
| 美型过滤 | 默认回避 **进击 / 电锯人 / 推子**；芙莉莲已回常驻 | 2026-07-21 / **修订 08-20** |
| 识别 | 原作 likeness + **标志装/妆** 硬锁 | 2026-07-21 实测 |
| 服装 | 原作装基底 + **略清凉** SFW | 2026-07-21 |
| 身材 | **纤细苗条大长腿** | 2026-07-21 |
| 默认视觉轨 | **半写实日漫**（非全写实主粮） | 2026-07-21 |
| **轨分离** | **写实/真人化 = 独立 explore pack**；不与半写实混包 | **2026-07-22** |
| **写实主体** | 写实轨 **不强制** 日漫 IP；氛围感美型（SFW）开放探索 | **2026-07-22 晚** |
| **写实优先级** | **颜值 + 身材美为主**；情节/杂乱氛围为辅，勿喧宾夺主 | **2026-07-22 更晚** |
| **写实反AI** | 必须硬锁手机原片缺陷；只写“写实+美女”仍会AI感 | **2026-08-11** |
| **回归二次元** | 全写实易丢角色特征；默认主粮改回风格炼金/二次元 | **2026-08-11** |
| 日帖主粮 | OP/火影/鬼灭 × 杂志/水彩海报/电影光；文案腿长/识别度 | 2026-07-21 晚 |
| 交付 | Prompt pack + **建议带 X 文案**（r7 起） | 2026-07-21 晚 |

---

## 时间线

### 2026-07-18 — 风格创新规则

| | |
|--|--|
| **Stamp** | `2026-07-18`（UTC+8，日级） |
| **Source** | 用户偏好 / `anti-convergence-recent.yaml` notes |
| **Status** | 仍有效（工艺包） |

**Takeaways**

- 每包 **≥4/8** 风格/介质为近 3 包未用。
- 禁止连续包循环固定小集合（刺绣 / 工笔 / 全息 / 塔罗 / 剪纸）。
- 已验证爆款语法（浮世绘 / 高定 assemble / 虫眼）每包 **≤2**。

**落地**

- `user-preferences.md` → style exploration  
- `anti-convergence-recent.yaml`

---

### 2026-07-20 — 8×8 同作 + 文案与 prompt 解耦

| | |
|--|--|
| **Stamp** | `2026-07-20`（UTC+8，日级） |
| **Source** | 用户明确；baseline 冻结前夜 pack **r25** |
| **Status** | 硬规则 |

**Takeaways**

- 默认 **8 张独立 9:16 = 同一 IP 的 8 个女角**（深池，非只 face #1）。
- **不要**在 image prompt 里强制写 “X girls, assemble~”（发帖 hook 可另写）。
- 一 prompt 一作品，不混 IP。

**落地**

- `user-preferences.md`  
- `creative-prompts-baseline.md`  
- Canonical pack: `brainstorm/2026-07-20-brainstorm-assemble-r25/`

---

### 2026-07-21 上午 — Baseline v1 冻结 + 写实轨道开跑

| | |
|--|--|
| **Stamp** | `2026-07-21`（日级；baseline freeze 日） |
| **Source** | 产品冻结 + 用户「试全写实 / 半写实」迭代 |
| **Status** | baseline 仍为产品形状参考 |

**Takeaways**

1. **Baseline v1 冻结**  
   - 文档：`creative-prompts-baseline.md`（Frozen at 2026-07-21）  
   - 形态：8×8、方案 α、GPT-Image-2、likeness + beauty 块。

2. **写实向分析沉淀**（`photoreal-hit-analysis.md`，updated 2026-07-21）  
   - 历史峰值：江户版画（插画）与 **半写实高定海报** 双路径都成立。  
   - 写实主粮应对标 **杂志级半写实**，不是洗衣店纪实街拍。

3. **服装安全线（X）**  
   - 允许清凉可读；禁止擦边/成人标签向（内衣外穿、过度深 V、湿身等）。

**Packs（同日早段）**

- `full-photo-r1` … `r4`、`semi-haute-r1`、`semi-real-r2` …

---

### 2026-07-21 午间前后 — 识别与身材硬反馈（用户实测）

| | |
|--|--|
| **Stamp** | `2026-07-21`（日级；用户测试反馈，会话内连续迭代） |
| **Source** | 用户硬反馈（全写实/半写实出图） |
| **Status** | **硬规则** |

**Takeaways**

| # | 结论 | 含义 |
|---|------|------|
| T1 | **原作标志装 + 妆容必须在** | 只留发色/高定换装 → 认不出；光影可写实，服装不能变路人 |
| T2 | **身材：纤细苗条大长腿** | 比例修长；避免粗短/Q 版 |
| T3 | **原作装可略清凉** | 短裙/露肩/轻薄面料/领口克制；非色情 |
| T4 | **半写实是 sweet spot** | 全写实可选；默认半写实日漫 |
| T5 | **美型 IP 过滤** | 默认回避 **进击的巨人、电锯人**（女角不够美型向） |

**落地**

- `user-preferences.md`（各条标 `user 2026-07-21`）  
- `franchise-pool.yaml` → `deprioritize_for_female_beauty` + `prefer_for_female_beauty`  
- `prompt_guide.md` 相关节  
- Packs：`semi-real-r3`（仍含 CSM/AOT 试）→ `semi-real-r4`（已剔除）

---

### 2026-07-21 午后 — 半写实连续出包（规则巩固）

| | |
|--|--|
| **Stamp** | `2026-07-21` 午后（日级 + 包序） |
| **Source** | 用户多次「再生成一组 Creative prompts」 |
| **Status** | 探索记录 |

| Pack | 意图 |
|------|------|
| **semi-real-r4** | 美型 S 级 + 原作装略清凉 + 无进击/电锯；杂志/水彩/夜编/电影等 |
| **semi-real-r5** | 换 IP 池（间谍/推子/SAO/小圆/鲁鲁修/EVA/钢炼/龙珠）+ 新场景 |
| **semi-real-r6** | 回 S 级 + 新场景（水族馆/神社/地铁/竹林…） |

**Takeaway**

- 规则已稳：**换 IP / 换场景** 做抗收敛，不改硬锁（装/身材/半写实/美型）。

---

### 2026-07-21 晚间 — 日帖数据复盘（公开 metrics 快照）

| | |
|--|--|
| **Stamp** | `2026-07-21` **UTC+8 日窗**（公开 Views/Likes 快照；**非**精确到分钟） |
| **Source** | 用户要求分析 @DracoVibeCoding 当日 AIGC 图帖 |
| **Status** | **证据级**（会随时间变；用 Like/View 优于纯 Views） |
| **Full write-up** | `2026-07-21-daily-post-analysis.md` |

**榜单要点（快照）**

| 信号 | 内容 |
|------|------|
| 赞王 | OP 半写实杂志 + 文案「腿比命长」 |
| 效率王 | 火影半写实水彩 hybrid 海报（Like/View ~1.4%，BM 高） |
| 中盘 | 鬼灭半写实电影静帧 |
| 高看低赞 | BLEACH **全写实**胶片 |
| 弱 | 咒术普通日光校园海报；**电锯人**赞率垫底 |
| 过新勿判 | EVA 海边、OP 水族馆 |

**Takeaways（产品动作）**

1. 主粮：**半写实 × OP/火影/鬼灭级 × 杂志/海报/电影光 × 原作装略清凉 × 大长腿**  
2. 全写实：**降权**（可看不可爱）  
3. 电锯人：**维持 default-avoid**（数据验证）  
4. Pack 配比：**≥4/8 主粮，≤2/8 场景探索**  
5. 发帖文案：**腿长 / 识别度 hook** 有效  

**落地**

- `user-preferences.md` → Daily post evidence 2026-07-21  
- `gene-leaderboard.yaml` → `semi-real-magazine-op-legs` / `semi-real-watercolor-poster-naruto`  
- `2026-07-21-daily-post-analysis.md`

---

### 2026-07-21 更晚 — 按 takeaways 出 r7 + 带帖子文案

| | |
|--|--|
| **Stamp** | `2026-07-21` 晚（日级；用户：「是不是帮我带上帖子文案？」→ 是） |
| **Source** | 用户确认交付形态 |
| **Status** | 交付惯例（建议升硬偏好） |

**Takeaways**

- 数据驱动包：`prompt` + **X 短文案** 一并交付。  
- Pack 形状：**4 主粮 + 2 次粮 + 2 探索**。  
- 咒术探索改 **杂志影棚**，避开当日弱的「普通日光校园」。

**落地**

- Pack：`brainstorm/2026-07-21-brainstorm-semi-real-r7/`  
- 文案例：`ONE PIECE girls~ 这回真的腿比命长了！` 等  

---

### 2026-07-22 — 文档治理：时间戳 takeaways 整理

| | |
|--|--|
| **Stamp** | `2026-07-22`（UTC+8，编译日） |
| **Source** | 用户：「是否已记录 takeaways 并标时间戳？」→ 要求按时间戳整理一份 |
| **Status** | 本文件 |

**Takeaways**

- 既有结论曾散落在 prefs / franchise-pool / daily analysis / leaderboard；**需要单一时间线日志**。  
- 本文件为 **append-only 时间线**；精确时刻缺失处显式标「日级 / 快照」。

**落地**

- 本文件：`experiments/_meta/takeaways-log.md`  
- 交叉引用见 `user-preferences.md`

---

### 2026-07-22 — 写实轨与半写实轨分离（独立 explore）

| | |
|--|--|
| **Stamp** | `2026-07-22`（UTC+8，日级） |
| **Source** | 用户明确：写实类做**独立 explore**，不要和半写实混在一起 |
| **Status** | **硬流程** |

**Takeaways**

1. **半写实 pack** = 默认主粮交付（杂志/海报/电影光等）；包内 explore 仅限 **同轨场景/构图**，不夹真人化模板。  
2. **写实 / 真人化 pack** = 独立 slug（`photoreal-rN` / `realism-explore-rN`），整包 8 条都在写实语法内实验（可吸收李岳/南鸢技巧）。  
3. 理由：混包会 **稀释 A/B 信号**（日帖已见全写实高看低赞 vs 半写实高赞率）；风格语法、文案 hook、发帖预期都不同。  
4. 两轨共享：白名单 IP、8×8、原作装、大长腿、SFW、likeness。  
5. 用户只说「再出一组」→ **默认半写实**；说「写实/真人化 explore」→ 才出写实独立包。

**落地**

- `user-preferences.md` → Track separation  
- 本日志条目  
- `photoreal-hit-analysis.md` 补注  
- 研究笔记：`research-liyue-ai-photoreal-prompts.md` / `research-nanyuan0412-photoreal-prompts.md` 仅服务写实轨

---

### 2026-07-22 晚 — 写实轨主体放开：不强制日漫 IP

| | |
|--|--|
| **Stamp** | `2026-07-22` 晚（UTC+8，日级） |
| **Source** | 用户：写实版可不拘束知名日本动漫 IP；能烘托氛围感女性美丽身材即可（非色情非擦边） |
| **Status** | **写实轨硬偏好**（半写实轨仍绑方案 α IP） |

**Takeaways**

1. **Photoreal explore** 默认主体 = **氛围 + 美型成年女性 + 修长身材（SFW）**，不强制同作 8 女 assemble。  
2. OC / 时尚生活 / 旅途 / 咖啡馆 / 电影静帧感 / 纪实私密日记等均可试。  
3. 日漫 IP 写实 = **可选**，仅当用户点名或做 A/B（如 photoreal-r1 IP 包）。  
4. **半写实主粮** 规则不变：全球大作白名单 + 8×8 同作。  
5. 两轨仍分离；写实包 slug 可标 `oc` / `atmosphere` / `non-ip`。

**落地**

- `user-preferences.md` photoreal subject policy  
- 本条目  
- `photoreal-hit-analysis.md`  
- 下一包建议：`photoreal-r2` 氛围 OC 向，非 IP assemble

---

### 2026-07-22 更晚 — 写实轨：颜值与身材优先

| | |
|--|--|
| **Stamp** | `2026-07-22` 更晚（UTC+8） |
| **Source** | 用户：主要还是要把女性的颜值和身材的美体现出来 |
| **Status** | **写实轨硬优先级** |

**Takeaways**

1. Photoreal 画面 **第一读数** = 脸好看 + 身材比例（大长腿、纤细修长）。  
2. 氛围、道具 clutter、叙事回眸 = **服务美**，不能盖过脸与身材。  
3. Adam 随拍系列可借鉴自然光与肤质，但 **不做情节喜剧主包**。  
4. 模板结构建议：先写五官/皮肤/身材/全身或七分腿线 → 再写光与场景签名。  
5. 半写实 IP 主粮不变。

**落地**

- `user-preferences.md` beauty-first  
- 本条目  
- pack 示例：`photoreal-r4` beauty-first

---

### 2026-08-11 — 写实仍AI感：必须硬锁「真机缺陷」

| | |
|--|--|
| **Stamp** | `2026-08-11`（UTC+8） |
| **Source** | 用户：试了若干 prompts，觉得没学到博主真实感，仍强 AI 感 |
| **Status** | **写实轨硬约束** |

**Takeaways**

1. 仅写「全写实 + 美女 + 毛孔」不够，模型仍走 AI 精修默认。  
2. 必须**开篇钉死成像**：iPhone/26mm 直出、未精修、噪点、局部过曝、轻倾斜、压缩感。  
3. 负向要砍：AI感、完美对称、塑料/陶瓷、电影布光、HDR、网红医美脸。  
4. 颜值身材仍是内容主角，但必须长在「真机照片」上。  
5. 参考 pack：`2026-08-11-brainstorm-photoreal-r5`。

**落地**

- `user-preferences.md` anti-AI dialect  
- `photoreal-r5`  
- 本条目

---

### 2026-08-18 — 放开男性 + 强冲击构图（仅分析，未出包）

| | |
|--|--|
| **Stamp** | `2026-08-18` |
| **Source** | 用户：下一批可不限女角；探索极具视觉冲击构图；回顾数月 X 帖男角与构图数据 |
| **Status** | 分析完成；用户选择先不出 prompts |

**Takeaways（摘要）**

1. **女角炼金仍是主粮**；男角历史有曝光，但公开帖里近年主发仍偏 girls；男角应用 **超高辨识名**（路飞/鸣人/一护/五条级）做探索位。  
2. **构图冲击已验证：** 虫眼巨物 ~22 万级；「居中 + 强烈透视畸变 + 低视角」在 8 月北斋·敦煌帖有高 Views；低视角是稳定增益插件。  
3. 下一包建议轴：**构图 > 性别**；性别作对照变量（同构图男女各半或 3男5女）。  

详见对话分析正文。

### 2026-08-20 — 2.5D / 3D 风格探索包

| | |
|--|--|
| **Stamp** | `2026-08-20` |
| **Source** | 用户：此前偏 2D，测试 2.5D/3D 描述词与效果 |
| **Status** | pack `25d3d-r1` 已交付 |

**Takeaways**

1. 立体词优先：toon shader、手办棚拍、纸雕、黏土、UE5+半写实日漫、车库套件、分层景深。  
2. 禁真人摄影主词；一律半写实日漫 + 原作锁。  
3. 待测：哪几味冲击强且不丢脸。  

---

### 2026-08-22c — 鬼灭 8图=8人：男仅伊之助 + 女7

| | |
|--|--|
| **Stamp** | `2026-08-22`（UTC+8） |
| **Source** | 用户：12人抽8张不够 Smart；男只留伊之助，其余7留给女 |
| **Status** | 已改模板 + prefs / franchise-pool |

**Takeaways**

1. **pool size = image count**：8 张 → named pool **正好 8 人**，尽量一人一张。  
2. 默认池：**嘴平伊之助** + 忍 / 蜜璃 / 祢豆子 / 香奈乎 / 珠世 / 堕姬 / 产屋敷彼方。  
3. 废止「12 抽 8」与默认 boys-primary（点名柱男时再临时加）。  

---

### 2026-08-22b — 鬼灭女槽：忍 / 蜜璃为核心勿挤掉

| | |
|--|--|
| **Stamp** | `2026-08-22`（UTC+8） |
| **Source** | 用户：怎么把蝴蝶忍搞丢了？甘露寺蜜璃怎么也没了？ |
| **Status** | 已修正 prefs / franchise-pool / 雾桥+无限城模板 |

**Takeaways**

1. **胡蝶忍、甘露寺蜜璃 = 女槽核心**；扩编堕姬/珠世/彼方时 **禁止为了塞 ≤10 删掉她们**。  
2. 鬼灭扩编满编 named pool **允许 10–12**。  
3. 误删已修：demonslayer-r1 的 01/02 池现为 12 人（含忍+蜜璃）。  

---

### 2026-08-22 — 鬼灭女池扩：堕姬 / 珠世 / 香奈乎 / 产屋敷银发女儿

| | |
|--|--|
| **Stamp** | `2026-08-22`（UTC+8） |
| **Source** | 用户：Demon Slayer 以后把堕姬、珠世、香奈乎、甚至鬼杀队家主的银发女儿也放进去 |
| **Status** | 已写入；后经 08-22b 补「忍/蜜璃勿挤掉」 |

**Takeaways**

1. 鬼灭仍 **boys-primary mix**；女槽 = **忍/蜜璃（核心）** + 祢豆子/香奈乎/珠世/堕姬/产屋敷彼方。  
2. **堕姬** = 成人艺妓形态（勿幼体）。  
3. **产屋敷彼方** 与祢豆子/香奈乎一样须 **明确成年再演绎**。  
4. 满编可 10–12，勿为新角删柱女。  

---

### 2026-08-21 — 美少女战士改为全女池

| | |
|--|--|
| **Stamp** | `2026-08-21`（UTC+8） |
| **Source** | 用户：Sailor Moon 以后请做成全女性角色 |
| **Status** | 已写入 franchise-pool / prefs / playbook；r18-04 已改 |

**Takeaways**

1. **美战例外：** 在「同作男女混搭」总规则下，**Sailor Moon = female_only**，不混地场卫等男角。  
2. 池 = 内/外战士女主创；小小兔须成年再演绎或轮空。  

---

### 2026-08-20b — 常驻扩至 11：胆大党 / 一拳超人 / 芙莉莲

| | |
|--|--|
| **Stamp** | `2026-08-20`（UTC+8） |
| **Source** | 用户：以后每次 Creative prompts 新增胆大党、一拳超人、葬送的芙丽莲；男女混搭主创；群像可达 10 人；包规模选 11 槽全覆盖 |
| **Status** | 已写入 franchise-pool / prefs / playbook / skill |

**Takeaways**

1. **常驻 11** = 旧 8 + **胆大党 / 一拳超人 / 葬送的芙莉莲**；默认 Creative 包 **11 模板全覆盖**。  
2. **芙莉莲撤出** `deprioritize_for_female_beauty`（推翻 08-14 美型降权）；推子仍降权。  
3. 同作 **男女混搭 + 主要角色优先**；群像 named pool **≤10**。  
4. key_cast 已补三作主创池示例。  

**落地**

- `franchise-pool.yaml` → `resident_roster.count: 11` + `key_cast_priority`  
- `user-preferences.md` / `style-alchemy-playbook.md` / skill `brainstorm-mode.md`  

---

### 2026-08-19b — 同作可同时含 boys & girls

| | |
|--|--|
| **Stamp** | `2026-08-19` |
| **Source** | 用户：同一动漫里同时包含 boys & girls，不要 only |
| **Status** | 已写入 prefs；pack r15 |

**Takeaways**

1. 默认：`random pick one from {男主创…, 女主创…}` 同池。  
2. 服装必须性别分支。  
3. 鬼灭：混合池内男名略多。  
4. 文案可用 `cast～` / `boys & girls～`。  

---

### 2026-08-19 — 鬼灭 boys 为主 + 全 IP 主创优先

| | |
|--|--|
| **Stamp** | `2026-08-19` |
| **Source** | 用户：鬼灭以 boys 为主 girls 为辅；prompts 最好呈现主要关键角色 |
| **Status** | 已写入 franchise-pool / prefs / playbook |

**Takeaways**

1. **鬼灭**默认男主叙事：`male_primary`；女角少数或显式 girls 帖。  
2. 8 连优先 **主创/柱/高辨识脸**（named pool 或 random +「优先主要关键角色」）。  
3. 示例人物行：  
   `random pick one from {灶门炭治郎, 我妻善逸, 嘴平伊之助, 富冈义勇, 炼狱杏寿郎, …}`  

---

### 2026-08-18b — 先大胆探索冲击力，勿过早收敛爆款

| | |
|--|--|
| **Stamp** | `2026-08-18` |
| **Source** | 用户：不急于收敛到已验证爆款；应大胆探索极具视觉冲击的风格与构图 |
| **Status** | 已写入 prefs + playbook §6 冲击力探索模式 |

**Takeaways**

1. 已验证语法（峰值水墨剪纸、虫眼、透视畸变、高定 assemble）= **≤2/8 锚点**，不是探索包主菜。  
2. 探索包主轴 = **新构图族 + 硬冲击介质**；可用 `axis: impact-explore`。  
3. 性别放开与冲击探索可并行，但仍先服务「视觉冲击」变量。

---

### 2026-08-17 — 姿态池 random pick（GPT-Image-2）

| | |
|--|--|
| **Stamp** | `2026-08-17` |
| **Source** | 用户：可用 `random pick one gesture from {gestures}` 让 8 张同 IP 姿态更散 |
| **Status** | 已写入 prefs / playbook 默认骨架 |

**Takeaways**

1. 同 IP × 8 图：在 prompt 内给 **4–8 条 SFW 姿态**，用  
   `姿态：random pick one gesture from {…}`（或中文「从下列随机选一种」）。  
2. 池内每条写清手脚/重心；禁止项不要进池。  
3. 可与固定主题+风格串并存；比单写死一种站姿更适合 8 连抽。  

---

### 2026-08-17 — 风格词：半写实二次元 → 半写实日漫

| | |
|--|--|
| **Stamp** | `2026-08-17` |
| **Source** | 用户：风格里「半写实二次元」改为「半写实日漫」 |
| **Status** | 默认用语已切换；炼金包 r1–r10 模板已批量替换 |

---

### 2026-08-17 — 姿态多样，告别站桩海报感

| | |
|--|--|
| **Stamp** | `2026-08-17`（UTC+8） |
| **Source** | 用户：肢体动作要多样；凸显苗条姣好但不色情 |
| **Status** | 已写入 prefs/playbook；pack r10 |

**Takeaways**

1. 默认易漂「人物海报站桩」→ 每帖写 `姿态：` 具体动作。  
2. 包内 ≥6 种姿态；用走/回眸/倚/坐/道具姿等自然露腰腿线。  
3. 禁色情姿态语义；不写性感/诱惑。  
4. 仍可轻微低视角强化腿长。  

---

### 2026-08-15 — 炼金常驻 IP 锁定 8 部

| | |
|--|--|
| **Stamp** | `2026-08-15`（UTC+8） |
| **Source** | 用户确认常驻：OP、NARUTO、BLEACH、Sailor Moon、Demon Slayer、Fate、JJK、SAO |
| **Status** | 已写入 franchise-pool / user-preferences / playbook |

**Takeaways**

1. 默认炼金/女角包 **只抽常驻 8**，不再默认鲁鲁修/间谍/EVA/芙莉莲等。  
2. 档位：S 流量三（OP/火影/死神）> 美战+鬼灭 > Fate/咒术/刀剑补充。  
3. 典型 8 槽 = 一 IP 一模板。  

---

### 2026-08-15 — 账号 AIGC 爆款复盘 → 中国风强化炼金

| | |
|--|--|
| **Stamp** | `2026-08-15`（UTC+8） |
| **Source** | 用户：风格里填中国风/绘画；review @DracoVibeCoding 爆款 |
| **Status** | 已落地 r7 |

**Takeaways**

1. **峰值（8/1 NARUTO）** 持续爬到 ~447k views：`国画水墨写意 + 北斋 + 浮世绘 + 极繁 + 宫廷剪纸` — 东方工艺大乱炖。  
2. **近期 8/14**：BLEACH 墨金+浮世绘月 ~19k/894♡ 最强；OP 江户、火影工笔樱中上；**玻璃荧光咒术**偏弱。  
3. 中国介质是峰值**主料**不是点缀；应用具体词：青绿/敦煌/永乐宫/景泰蓝/皮影/朱砂/碑拓/云锦…  
4. 少用空词「中国风」；风格串写工艺名；可中日混搭复刻峰值语法。  

**落地**

- `style-alchemy-playbook.md` 样本表更新  
- `brainstorm/2026-08-15-brainstorm-style-alchemy-r7/` 8 条国风强化模板  

---

### 2026-08-14 — 芙莉莲 / 我推的孩子 女角不够出彩

| | |
|--|--|
| **Stamp** | `2026-08-14`（UTC+8） |
| **Source** | 用户：芙莉莲和我推的孩子女性角色不够出彩，换其他著名动漫女角 |
| **Status** | 已落地 |

**Takeaways**

1. 炼金包默认 **不再用** 芙莉莲、我推的孩子（美型/吸睛不足主粮预期）。  
2. 替换优先：**刀剑神域、叛逆的鲁鲁修**（及 Fate / EVA / 龙珠 / 间谍 等美型向）。  
3. Pack：`style-alchemy-r6` = r5 的 01–06 + 新 07 SAO 云海浮空城 + 08 鲁鲁修红月露台。  

**落地**

- `franchise-pool.yaml` → 二者进 `deprioritize_for_female_beauty`  
- `user-preferences.md` 美型过滤更新  
- `brainstorm/2026-08-14-brainstorm-style-alchemy-r6/`

---

### 2026-08-11 — 回归二次元；风格炼金术复盘

| | |
|--|--|
| **Stamp** | `2026-08-11`（UTC+8） |
| **Source** | 用户：写实已基本看不出动漫角色特征，回归二次元；并据自己近期 AIGC 帖总结「风格炼金术」 |
| **Status** | **默认主粮切换** |

**Takeaways**

1. Photoreal 与「原作可识别」冲突大 → 写实轨降权。  
2. 用户自测爆款形态 = **风格炼金术**：多介质 `A+B+C` 短 prompt × 大 IP 女 × 8 独立 9:16。  
3. 峰值例：水墨+北斋+浮世绘+极繁+宫廷剪纸 × NARUTO ~159k views。  
4. 文案固定「风格炼金术：{配方}」+「{IP} girls～」+ 全文可复制 prompt。  
5. 详见 `style-alchemy-playbook.md`。

**落地**

- `user-preferences.md` 默认轨重置  
- `style-alchemy-playbook.md`  
- 本条目

---

## 相关文档索引

| 文档 | 角色 |
|------|------|
| `user-preferences.md` | 现行硬偏好 |
| `creative-prompts-baseline.md` | Baseline v1 冻结 |
| `franchise-pool.yaml` | IP 白名单 + 美型 deprioritize |
| `photoreal-hit-analysis.md` | 写实/半写实历史与安全线 |
| `2026-07-21-daily-post-analysis.md` | 单日发帖证据全文 |
| `gene-leaderboard.yaml` | 公式冷启动 + 日帖公式 |
| `anti-convergence-recent.yaml` | 近期介质黑白名单 |
| `brainstorm/2026-07-20-…-r25/` | Baseline 规范包 |
| `brainstorm/2026-07-21-…-semi-real-r7/` | 日帖 takeaways 应用包 |

---

## 追加模板（复制用）

```markdown
### YYYY-MM-DD [HH:MM] — 标题

| | |
|--|--|
| **Stamp** | `YYYY-MM-DD HH:MM`（UTC+8）或日级 |
| **Source** | 用户 / 日帖 metrics / 出图实测 |
| **Status** | 硬规则 / 证据级 / 探索 |

**Takeaways**

- …

**落地**

- 改了哪些文件 / pack id
```
