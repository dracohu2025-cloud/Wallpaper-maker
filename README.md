# Wallpaper-maker / AIGC Creative Copilot

本地优先的 **X/Twitter 向 AIGC 创作实验台**。

当前主交付已收敛为：

> **为 ChatGPT · GPT-Image-2 设计可粘贴的 prompt template 头脑风暴包**  
> （系统化探索风格 / 介质 / IP / 构图，而不是默认用 Grok Imagine 本地出终稿）

### ★ Creative prompts baseline (v1 · 2026-07-21)

| | |
|--|--|
| 规则冻结 | [`experiments/_meta/creative-prompts-baseline.md`](experiments/_meta/creative-prompts-baseline.md) |
| 样板包 | [`experiments/brainstorm/2026-07-20-brainstorm-assemble-r25/`](experiments/brainstorm/2026-07-20-brainstorm-assemble-r25/) |
| 形状 | **8 条模板 × 每条 8 张 9:16 × 同作 8 女角** · 全球大作白名单 · 原作锁定 + 美颜块 · 风格持续开新 |

设计规格与实现计划仍在 `docs/superpowers/`，完整应用（FastAPI + React）尚未开工。

## 目录结构

```text
Wallpaper-maker/
├── README.md                 # 本文件
├── prompt_guide.md           # ★ Prompt 写作与探索规范（必读）
├── wallpaper_reference.md    # 账号早期高曝光帖索引
│
├── docs/
│   └── superpowers/
│       ├── specs/            # 产品/架构设计
│       └── plans/            # 实现计划（本地 monolith TDD）
│
├── experiments/              # 实验账本
│   ├── INDEX.md
│   ├── _meta/                # 偏好、反收敛、介质清单、leaderboard、参考图
│   ├── brainstorm/           # GPT-Image-2 模板包（主路径）
│   └── runs/                 # 本地 Imagine 试跑与审计（辅路径）
│
└── .grok/skills/
    └── aigc-creative-pipeline/   # Agent skill：头脑风暴交付 + 可选闭环
```

## 快速使用

1. 读 `prompt_guide.md` 与 **baseline** 文档（见上）  
2. **默认样板：** `experiments/brainstorm/2026-07-20-brainstorm-assemble-r25/templates/`  
3. 把某条 `.txt` 贴进 ChatGPT（GPT-Image-2）  
4. 发帖后可选：把帖子 URL 交给 Agent 写回 metrics / leaderboard  

Agent 指令示例：`/aigc-creative-pipeline` 或「再生成一组 creative prompts」。

## 关键约束（摘要 · 对齐 baseline v1）

- 有人物 → **全球大作白名单**（`franchise-pool.yaml`），默认 **女性**，**东亚审美**  
- **一条 prompt = 一部作品 · 8 图 · 8 女角**  
- **原作形象锁定句** + **女性美颜块** 必写  
- **介质 / 风格持续开新**（反收敛）  
- 禁止红日/旭日国旗意象；道具手持或腰侧；非色情  
- 生产质量主路径：**GPT-Image-2 短中文模板**
