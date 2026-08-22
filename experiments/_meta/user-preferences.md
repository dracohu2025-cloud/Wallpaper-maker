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
- **Resident roster 常驻 11（user 2026-08-20, hard default for alchemy / Creative packs）：**
  Default brainstorm / 风格炼金 packs use **only** these franchises
  (see `franchise-pool.yaml` → `resident_roster`):
  1. **ONE PIECE** 2. **NARUTO** 3. **BLEACH** 4. **Sailor Moon**
  5. **Demon Slayer** 6. **Fate** 7. **Jujutsu Kaisen** 8. **Sword Art Online**
  9. **胆大党 Dandadan** 10. **一拳超人 One Punch Man** 11. **葬送的芙莉莲 Frieren**
  - **S-core traffic：** OP / NARUTO / BLEACH  
  - **A-core：** Sailor Moon / Demon Slayer  
  - **A-supplement：** Fate / 咒术 / 刀剑  
  - **A-added 2026-08-20（每包必含）：** 胆大党 / 一拳超人 / 芙莉莲  
  **Default pack = 11 templates = one per resident IP** (full coverage).
  Do **not** default-insert 推子/进击/电锯/鲁鲁修/间谍/EVA/龙珠等常驻外 IP
  unless user names them.
- **Gender skew for performance:** Female casts often perform strongly, but
  **same-IP mixed gender is preferred** when exploring / default alchemy
  (user 2026-08-19 / 2026-08-20): one template’s images should draw **both
  boys and girls** from the same franchise via a shared named **main-cast**
  pool — not girls-only or boys-only unless user asks. Present **主要角色** first.
  **鬼灭之刃（user 2026-08-22c）:** 默认 **8图=8人**：男只留 **嘴平伊之助**，
  其余 **7女**（忍/蜜璃核心 + 祢豆子/香奈乎/珠世/堕姬/产屋敷彼方），
  尽量一人一张、互不重复。勿再 12 人抽 8 张。点名要柱男混搭时再临时加男。
  **美少女战士（user 2026-08-21）:** **全女性角色** — do **not** mix 地场卫 or
  other males; named pool = 内/外战士等女主创 only（小小兔等须成年再演绎或轮空）.
- **Main-cast priority + ensemble up to 10 (user 2026-08-19 / 2026-08-20):**
  Prefer **主要关键角色** (high recognition). Prefer:
  `random pick one from {主创男1, 主创男2, 主创女1, 主创女2, …}`
  or `random adult character from {IP}` +「优先主要关键角色（含男女）」.
  For **群像剧** with many core cast members, the named pool in one prompt may
  list **up to 10** characters (not filler side characters).
  Clothing line must be **gender-aware**: female → 短袖/露肩/短裙短裤轻薄+苗条长腿；
  male → 原作装挺拔修长，勿套女角短裙露肩话术.
- **鬼灭女池 + 8=8 规则（user 2026-08-20 / 22 / 22b / 22c）:**
  Default Demon Slayer 8-image prompt named pool（**正好 8 人，一人一张**）:
  **嘴平伊之助**（唯一男）+ **胡蝶忍、甘露寺蜜璃、灶门祢豆子、栗花落香奈乎、珠世、堕姬、产屋敷彼方**。
  - **忍 / 蜜璃：** 女槽核心，勿挤掉。
  - **祢豆子 / 香奈乎 / 产屋敷彼方：** **明确成年再演绎**。
  - **堕姬：** **成人艺妓形态**，禁止幼体。
  - Smart rule: **pool size = image count**；禁止 12 抽 8。
- **咒术女槽（user 2026-08-20）:** Prefer **冥冥**；**不要用家入硝子**
 （替换硝子位）。钉崎/真希/歌姬等仍可用。
- **常驻 IP 混性别优化（讨论中 user 2026-08-20）:** Fate / SAO 女向或池偏窄，
  混男女后可考虑换成 **鲁鲁修、钢炼、龙珠、EVA** 等男女主创都强的作品；
  替换需用户确认后再改 `resident_roster`（当前仍保留 Fate/SAO，另加胆大党/一拳/芙莉莲）。
- **One franchise per prompt:** Each person template = **one Japanese anime**.
  Default **8 independent 9:16** from that IP’s main-cast mix (gender OK).
  Do **not** require “X girls, assemble~” in the image prompt (caption may say
  `cast～` / `boys & girls～`). Rotate faces within the key pool (≤10 names).
- **East Asian aesthetic for audience (中日韩粉丝画像):** Prefer characters and
  visual reads that fit **East Asian beauty aesthetics** popular with CJK fans
  (东亚面孔/发型/妆感气质：精致五官、常见日韩系发色与造型、动漫东亚女主感).
  Prefer JP anime IPs whose leads already read as East Asian; deprioritize packs
  centered on strongly Western/European-coded looks unless the user asks.
  When styling 清凉/时尚 clothing, keep CJK fashion-readable (日韩街头、清冷妆、
  盐系/甜酷等), not generic Western catalog models.
- **Female-beauty IP filter (user 2026-07-21 / 2026-08-14 / revised 2026-08-20):** Prefer franchises whose female
  designs read as **conventionally beautiful / 美型** for CJK fan aesthetics.
  **Default-avoid** works whose female casts feel rough, utilitarian, or not
  “pretty-girl first” — user examples: **进击的巨人、电锯人**；以及 **我推的孩子**
  （女角不够出彩，炼金默认不用）.
  **例外（user 2026-08-20）：葬送的芙莉莲已回常驻 11**，作男女混搭主创用，
  **不再**按美型过滤默认排除。Also deprioritize other low-beauty-read titles in
  `franchise-pool.yaml` → `deprioritize_for_female_beauty`.
  Do not use those IPs in default brainstorm packs unless the user names them.
  Beauty / alchemy default = **常驻 11** only; 鲁鲁修/间谍/EVA/龙珠等仅点名探索.
- **Canon likeness lock:** For any named anime IP character, every prompt template
  must include an explicit line such as:
  `人物形象须与其在原作动漫中的形象高度一致，关键发型/发色/五官气质/标志特征清晰可辨，避免换成认不出的路人脸。`
  Do not rely only on the name; add 2–4 identity cues AND the likeness lock sentence.
- **Canon costume + makeup (hard, user 2026-07-21 test feedback):** Especially in
  **full photoreal / semi-real**, keep **original signature outfit and makeup**
  (原著标志性服饰与妆容). High-fashion redesign that only keeps hair color is NOT
  enough — viewers cannot recognize the character. Prefer:
  `穿着原作中的标志性服装（保留轮廓/配色/标志配件），妆容与经典造型一致；摄影/光影可写实，但不要换成认不出的现代路人装。`
  Optional: slight fabric realism / photo-grade materials, but **silhouette +
  colors + signature accessories** must stay. Bold cool / 清凉 is OK only if it
  is still clearly the canon look (or a very light summer variant that keeps
  all signature parts).
- **Female beauty detail block (required for female person templates):** When slots
  are female characters (IP or otherwise), add beauty/skin + body lines, e.g.:
  `韩系女神感，高亮牛奶肌，detailed skin texture & pores & moles，眼睛大而清透。`
  `身材纤细苗条，大长腿，比例修长，腰肢纤细。`
  **Body (hard preference, user 2026-07-21):** Always **slim / slender with long legs**
  (纤细苗条大长腿). Avoid thick/stocky/chibi proportions. Do not override canon
  hair/eye color or signature traits. Keep clothing non-edge / non-porn.
- **Pose / body-language diversity (user 2026-08-17):** Default packs have drifted to
  static 「人物海报式」站桩。Alchemy/person templates should **explicitly vary pose**
  via a short `姿态：` or pose clause inside `主题：` — not only face-forward stand.
  Goal: show **slim elegant figure and long legs** through motion/weight/angle,
  **without** erotic posing.
  **Prefer (SFW 美型):** 回眸、侧身重心、单手叉腰、轻倚栏杆/桥索、行走迈步瞬间、
  微微仰头看光/月、整理发丝侧面、持标志道具准备动作、转身衣摆、坐船舷/缘侧
  （双膝并拢优雅）、低视角迈步（脚着地）、风中驻足。
  **Avoid (擦边/色情向):** 过度俯身强调胸部、大开腿、跪爬、趴卧、湿身贴身、
  情趣扭胯、内衣外穿姿势、镜头对准胸/臀特写。不写「性感/诱惑/撩人」等词。
  Still allow optional `轻微低视角` for leg line when pose is standing/walking.
  Pack rule: within an 8-template pack, **≥6 distinct pose types**; avoid all-8
  「正面站立双手自然下垂」.
- **Gesture pool random pick (user 2026-08-17, preferred for 8× same-IP gen):**
  GPT-Image-2 can sample within one prompt via:
  `姿态：random pick one gesture from {A, B, C, D, …}`
  (or Chinese: `从下列姿态中随机选一种：{…}`).
  Put **4–8 SFW 美型姿态** in the braces so each of the 8 images can differ
  without writing 8 separate templates. Keep every option in the pool **explicitly
  non-erotic** (same prefer/avoid lists above). Can combine with a fixed scene
  theme + style stack. Prefer this **inside** each resident-IP template when the
  deliverable is「同 IP 出 8 张」; packs may still assign different *default*
  pose hooks per IP for anti-convergence of themes.
- **Provider target for production quality:** GPT-Image-2 via ChatGPT short templates.
- **Primary delivery:** Prompt-template brainstorm packs, not local Imagine gen.
- **Style exploration must be aggressive:** do not default to “anime illustration +
  new theme,” and do **not** recycle the same craft set (embroidery / gongbi /
  hologram / tarot / papercut) every pack. Each pack: **≥4/8 styles unused in
  last 3 packs**; proven hits (ukiyo-e / haute / worm-eye) **≤2 per pack**.
  Push true medium/style novelty (LEGO, bronze, thermal, pop, Bauhaus, riso,
  cloisonné, Dunhuang mural, VHS, fashion croquis, etc.).
- **Bold visual-impact exploration (user 2026-08-18):** Do **not** prematurely
  converge on already-validated hit grammars (峰值水墨北斋剪纸、虫眼巨物、
  强烈透视畸变、半写实高定 assemble 等). Those remain **optional ≤2/8** as
  anchors or A/B controls — the **majority** of an explore pack should try
  **unproven but high-impact** style stacks **and/or** composition forms
  (extreme scale, radical camera, optical phenomena, material shocks, graphic
  geometry, cinematic set-pieces). Label such packs `axis: impact-explore`.
  Gender may be mixed (male ultra-high-recognition allowed) when the axis is
  impact-explore; default alchemy main grain can stay female-majority.
- **No red sun / rising-sun / national-flag symbolism** in default templates.
- **Canon costume first + lightly cooler夏日写真 (user 2026-07-21 / 2026-08-11):**
  Keep **原作风格/标志装**：轮廓、主色、标志配件、经典妆容必须在，否则难认。
  **允许**在原作装基础上更夏日一点的剪裁（缩短裙摆、略露肩/锁骨、轻薄面料、短袖、领口略开但克制），仍一眼是该角色。
  Avoid: 整套换成现代路人装；内衣外穿、透视、过度深V、湿身、情趣化、性暗示姿势。
  **Alchemy short-stack (user 2026-08-11):** Prefer **concrete garment cues**, do **not**
  put the word `清凉` (or 性感/暴露) in the prompt. Example person line:
  `保留原作标志装的轮廓、主色与标志配件，短袖或露肩剪裁、短裙或短裤比例、轻薄面料，身材苗条纤细，腿修长纤细`
  Hit-post style also works: `吊带+短裙，身材苗条纤细，腿修长纤细` while still
  requiring 标志装轮廓/主色/配件 in 安全约束.
  Longer clothing line (semi-real / detailed packs) may still use 夏日写真化 phrasing
  if needed; alchemy default = concrete cuts only.
- **Default visual track (user 2026-08-11 reset):** **二次元为主** — especially
  **风格炼金术** (multi-medium style fusion short prompts × major IP females).
  User tested photoreal: **loses anime character recognizability** → photoreal is
  **deprioritized**, only when explicitly requested. Semi-real anime magazine/
  poster remains valid secondary. See `style-alchemy-playbook.md`.
  Still prefer **canon-readable identity** + major whitelist IP;
  alchemy posts use `random pick one from {主创男女池}`（同作混搭）+ 8 independent 9:16.
- **Style token「半写实日漫」(user 2026-08-17):** In alchemy style stacks and
  semi-real lines, use **`半写实日漫`**, not `半写实二次元`. Meaning unchanged:
  finer skin/cloth volume, still Japanese anime character look — **not** full
  photoreal / live-action. Optional in `{… + 半写实日漫 + …}`; clarify in 说明
  if needed: 「仍是日漫角色，不要全写实真人」.
- **Theme axis in alchemy (user 2026-08-11):** Explore **主题** as a second
  variable alongside style fusion — e.g. tarot-frame, festival lantern path,
  mirror double, worm-eye giant, train-window mood, stage solo, season-halo,
  folding-screen exit. Keep themes short, visual, **textless** (no nameplates).
  Pack example: `brainstorm/2026-08-11-brainstorm-style-alchemy-r2/`.
- **Do NOT default-add「动漫同人插画」(user 2026-08-11):** Hit style-alchemy
  posts do not require this phrase in the style stack. Character identity comes
  from `{IP}` + likeness cues. Optional only if user asks. See playbook.
- **Default visual track (user 2026-07-21, superseded in part):** Semi-realistic
  anime was interim sweet spot vs full photo; craft alchemy + 二次元 now preferred
  after Aug photoreal feedback.
- **Track separation — photoreal explore is independent (user 2026-07-22):**
  Do **not** mix full-photoreal / 真人化 explore templates into semi-real main packs
  (no more “6 semi-real + 2 photoreal” hybrid packs as default). Run **two
  separate brainstorm tracks**:
  | Track | Role | Pack slug hint | Default ask |
  |-------|------|----------------|-------------|
  | **semi-real** | Main grain / 默认「再出一组」 | `…-brainstorm-semi-real-rN` | Yes |
  | **photoreal / 真人化** | Independent explore only | `…-brainstorm-photoreal-rN` or `…-realism-explore-rN` | Only when user asks 写实/真人化/photoreal explore |
  **Semi-real track** keeps: 方案 α IP、同作 8 女、原作装+妆、大长腿、SFW 略清凉、likeness lock.
  **Photoreal track subject policy (user 2026-07-22 evening + beauty priority):**
  **Not bound** to famous JP anime IP. Open OC / lifestyle / fashion / travel
  scenes OK. **Primary goal (user 2026-07-22 late):** showcase **female face
  beauty (颜值)** and **body beauty (身材美)** first — 精致五官、韩系女神感、
  牛奶肌与通透眼神、纤细苗条大长腿、比例修长、腰肢纤细. Atmosphere, clutter,
  narrative grab-shots (e.g. Adam-style friend-call) are **supporting tools only**,
  never the main subject; if a prompt reads as “skit / messy room comedy” more
  than “beautiful woman,” rewrite. Still **non-porn / non-edge**, clearly adult,
  East Asian aesthetic default. Pack shape: **6–8 looks × 4 variants** or similar;
  not forced 8×8 same-IP. Optional IP-in-photoreal only if user asks.
  Techniques: liyue skin/camera, nanyuan light/pose for **beauty**, Adam only for
  light naturalism — not plot-first packs. Compare metrics within track.
- **Photoreal anti-AI dialect (user feedback ~2026-08):** User reports earlier
  photoreal packs still read as “AI”. Default photoreal templates must **lead with
  imaging defects**, not only “photorealistic + beauty”: phone/iPhone rear,
  unretouched/RAW-like, noise, local overexposure, slight tilt, micro skin
  (pores/vellus/asymmetry/oil), catchlights from real sources, long negatives
  banning plastic/AI-face/symmetry/cinema grade/HDR. Beauty face+body remain
  primary content, but must sit under true-phone look. See pack
  `2026-08-11-brainstorm-photoreal-r5` and research notes liyue/nanyuan/adam.
- **Daily post evidence 2026-07-21 (UTC+8):** Among same-day AIGC posts,
  **OP/Naruto semi-real magazine & watercolor poster** led likes / like-rate;
  **full photoreal** got views but weak like-rate; **电锯人** weakest; **鬼灭
  cinematic** solid mid; **咒术 plain sunny** weak that day. Prefer **semi-real
  pack** mix: ≥4/8 main-grain (OP·火影·鬼灭·死神半写实 × 杂志/海报/电影光),
  ≤2/8 **same-track** scene explore (still semi-real), default skip 电锯/进击.
  Caption hooks: 腿长 / 识别度. Full write-up:
  `experiments/_meta/2026-07-21-daily-post-analysis.md`.
- **Delivery with X captions (user 2026-07-21 evening):** When delivering
  data-driven / “再出一组” brainstorm packs, include **short X post captions**
  (legs / recognition hooks) alongside each prompt template. Reference pack:
  `brainstorm/2026-07-21-brainstorm-semi-real-r7/`. Label captions by track
  if posting photoreal explore (e.g. mark 写实实验).
- **Takeaways timeline (compiled 2026-07-22):** Chronological log with stamps:
  `experiments/_meta/takeaways-log.md` (append-only; UTC+8).
- **Props:** hand-held or hip-worn, never floating on chest.
