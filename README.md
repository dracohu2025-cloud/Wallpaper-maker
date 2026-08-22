# Wallpaper-maker / AIGC Creative Copilot

本地优先的 **X/Twitter 向 AIGC 创作实验台**。

## 当前主交付（2026-08）

> **为 ChatGPT · GPT-Image-2 设计可粘贴的 prompt template 头脑风暴包**  
> 主粮 = **风格炼金术**（多介质短中文 × 常驻大 IP）· 系统化反收敛  
> 不默认用 Grok Imagine 出终稿；全写实轨已降权（易丢角色识别）

### ★ 现行规则（先读这个）

| Doc | Role |
|-----|------|
| **[`experiments/_meta/CURRENT-RULES.md`](experiments/_meta/CURRENT-RULES.md)** | **现行探索方向与硬规则总览（2026-08-22）** |
| [`experiments/_meta/user-preferences.md`](experiments/_meta/user-preferences.md) | 硬偏好全文 |
| [`experiments/_meta/franchise-pool.yaml`](experiments/_meta/franchise-pool.yaml) | 白名单 + **常驻 11** + key_cast |
| [`experiments/_meta/style-alchemy-playbook.md`](experiments/_meta/style-alchemy-playbook.md) | 炼金公式 / 姿态池 |
| [`experiments/_meta/takeaways-log.md`](experiments/_meta/takeaways-log.md) | 时间戳结论（UTC+8） |
| [`prompt_guide.md`](prompt_guide.md) | Prompt 写作规范 |

历史冻结形状（2026-07-21，部分已被 superseded）：[`creative-prompts-baseline.md`](experiments/_meta/creative-prompts-baseline.md)

### 现行产品形状（摘要）

| 项 | 规则 |
|----|------|
| 默认包 | **11 模板 = 常驻 11 IP 各 1**（含胆大党 / 一拳超人 / 芙莉莲） |
| 每模板 | **8 张独立 9:16**；**尽量 pool size = 8（一人一张）** |
| 性别 | 默认同作 **男女主创混搭**；**美战全女**；**鬼灭默认男仅伊之助 + 女 7** |
| 风格 | 炼金串 + **半写实日漫**；姿态 `random pick one gesture from {…}` |
| 识别 | 原作 likeness + 标志装；女槽美颜 + 纤细大长腿；服装性别分支 |

最近样板包：

- 常驻 11：[`brainstorm/2026-08-21-brainstorm-style-alchemy-r19/`](experiments/brainstorm/2026-08-21-brainstorm-style-alchemy-r19/)
- 鬼灭 8=8：[`brainstorm/2026-08-22-brainstorm-style-alchemy-demonslayer-r1/`](experiments/brainstorm/2026-08-22-brainstorm-style-alchemy-demonslayer-r1/)

## 目录结构

```text
Wallpaper-maker/
├── README.md
├── prompt_guide.md
├── wallpaper_reference.md
├── docs/superpowers/          # 早期产品/架构规格（应用未开工）
├── experiments/
│   ├── INDEX.md
│   ├── _meta/                 # CURRENT-RULES · prefs · pool · playbook · takeaways
│   ├── brainstorm/            # GPT-Image-2 模板包（主路径）
│   └── runs/                  # 本地 Imagine 试跑（辅路径）
└── .grok/skills/aigc-creative-pipeline/
```

## 快速使用

1. 读 **`CURRENT-RULES.md`** + `prompt_guide.md`  
2. 打开最近炼金包 `templates/*.txt`，贴进 ChatGPT（GPT-Image-2）  
3. 发帖后可选：把 URL 交给 Agent 写回 metrics / leaderboard  
4. Agent：`/aigc-creative-pipeline` 或「再生成一组 creative prompts」

## 关键约束（现行）

- 有人物 → **方案 α 白名单**；默认只抽 **常驻 11**  
- **一条 prompt = 一部作品**；主创优先；`pool ≈ 出图张数`  
- **原作锁定** + 女槽美颜身材块；姿态池 SFW；无字 / 非色情 / 无旭日国旗  
- **反收敛**：新主题 × 新介质；见 `anti-convergence-recent.yaml`  
- `ip_trademark`：第三方 IP 发帖自担风险
