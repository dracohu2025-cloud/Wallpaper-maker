# AIGC X/Twitter 爆款图片创作副驾驶设计

日期：2026-07-11  
状态：已完成交互设计确认，等待书面规格复核  
目标用户：单用户（账号所有者本人）

## 1. 背景与目标

本项目希望构建一个本地优先的 AIGC 图片创作工具，帮助用户系统化地产生适合 X/Twitter 的高传播潜力图片。第一版定位为“创作副驾驶”，覆盖灵感整理、创意发散、Prompt 编译、多模型批量生成、人工筛选和作品包导出，不自动发布，也不自主运营账号。

产品不应成为现有作品的简单复刻器。账号历史爆款只用于抽象可迁移的传播机制和视觉语法；工具需要主动扩展到原创人物、萌宠、建筑、产品、自然、知识可视化、电影感场景、超现实摄影和文化混搭等赛道。

### 1.1 第一版成功标准

- 用户可以用一句 Brief 和可选参考图创建一次完整创作实验。
- 系统能输出保守、邻近、探索三档、共 12 个结构化创意候选。
- 用户可编辑候选内容基因，并选择一个或多个图像模型批量生成。
- 所有生成结果能追溯到 Brief、IdeaSpec、Prompt、模型、参数和父变体。
- 批量任务在部分失败、限流和应用重启后不会丢失已成功结果；无法确认供应商是否受理的请求不得自动重提。
- 用户可在统一画布中比较、收藏、淘汰、重试、创建分支并导出作品包。

### 1.2 第一版非目标

- 不自动抓取 X 趋势。
- 不预测或承诺“必然爆款”。
- 不自动发布、点赞、回复或托管 X 账号。
- 不实现多租户、登录、计费、团队权限或云端同步。
- 不引入多 Agent 自主编排。
- 不训练使用 X 数据的自有模型。

## 2. 数据核验范围与口径

通过账号所有者已登录的 X Analytics，按 impressions 降序核验账号创建以来的内容：

- 2025-11-01 至 2026-04-11：最高单帖约 1.5K impressions。
- 2026-04-12 至 2026-07-11：全部高曝光图片作品均出现在这一窗口。
- 本文将 30K impressions 作为“高曝光”工作阈值。
- impressions 不是独立用户数，数值会随时间继续变化。

参考文件列出 13 条作品；完整的 30K 以上列表为 23 条，漏项 10 条。若沿用参考文件最低约 38K 的阈值，则完整列表为前 18 条。

## 3. 完整高曝光作品列表

| Impressions | 作品 | X URL |
|---:|---|---|
| 602K | Naruto Girls × 江户版画 | https://x.com/DracoVibeCoding/status/2067543354175524998 |
| 340K | ONE PIECE girls, assemble | https://x.com/DracoVibeCoding/status/2061001562177286348 |
| 331K | BLEACH girls, show up | https://x.com/DracoVibeCoding/status/2060894636458365163 |
| 288K | Naruto girls, assemble | https://x.com/DracoVibeCoding/status/2061016104148099324 |
| 224K | Sakura 低机位角色海报 | https://x.com/DracoVibeCoding/status/2059948230658724025 |
| 149K | Naruto 江户版画 album #2 | https://x.com/DracoVibeCoding/status/2067555999461048634 |
| 132K | 写实自拍系列 | https://x.com/DracoVibeCoding/status/2060178021068448010 |
| 111K | 写实自拍第三弹 | https://x.com/DracoVibeCoding/status/2060535908643000420 |
| 100K | ONE PIECE girls become real | https://x.com/DracoVibeCoding/status/2060596913540563258 |
| 91K | Naruto girls seated | https://x.com/DracoVibeCoding/status/2060610798922367334 |
| 91K | 地铁写实美女 | https://x.com/DracoVibeCoding/status/2060273296940405229 |
| 78K | Emoji 表情控制实验 | https://x.com/DracoVibeCoding/status/2066171716553089231 |
| 77K | ONE PIECE 江户版画 album #1 | https://x.com/DracoVibeCoding/status/2067824153865105759 |
| 68K | 写实自拍第二弹 | https://x.com/DracoVibeCoding/status/2060337453098270922 |
| 58K | Welcome to ONE PIECE world | https://x.com/DracoVibeCoding/status/2061752369864687721 |
| 51K | ONE PIECE boys become girls | https://x.com/DracoVibeCoding/status/2061266804388028548 |
| 49K | VHS 恐怖护士系列 | https://x.com/DracoVibeCoding/status/2059584413072339262 |
| 39K | ONE PIECE 扑克牌 | https://x.com/DracoVibeCoding/status/2066752075770515486 |
| 36K | 地铁写实复刻 | https://x.com/DracoVibeCoding/status/2059873020785922090 |
| 32K | ONE PIECE 水彩角色海报 | https://x.com/DracoVibeCoding/status/2060937259428499939 |
| 32K | Which Nami do you prefer | https://x.com/DracoVibeCoding/status/2061386901572182056 |
| 31K | BLEACH 江户版画 | https://x.com/DracoVibeCoding/status/2067877999509438566 |
| 31K | 小兵视角 ONE PIECE 世界 | https://x.com/DracoVibeCoding/status/2065310286031282425 |

## 4. 高曝光作品特征

### 4.1 熟悉 IP × 陌生视觉容器

约 16/23 的高曝光作品使用 Naruto、ONE PIECE 或 BLEACH 等强认知 IP。头部作品并非普通角色复刻，而是将熟悉主体放入江户版画、时尚海报、真人摄影、扑克牌或 POV 场景等陌生容器。

可迁移公式不是“动漫美女”，而是：

> 熟悉主体 + 易识别特征 + 意外但协调的视觉重解释

### 4.2 系列化与多图组

23 条均为多图帖子，其中绝大多数使用四图组。统一模板替换人物、场景、色彩或表情，带来三个效果：

- 增加滑动和比较行为。
- 降低理解成本，强化系列识别。
- 为 album、第二弹和第三弹提供自然续作机制。

### 4.3 Prompt 也是内容产品

约 21/23 的帖子在文案中明示 Prompt 或模板。用户获得的不只是图片，也获得“我可以复现”的工具价值。参与钩子包括 Prompt、投票、选择题和可替换模板。

### 4.4 曝光与互动率应分开建模

高 impressions 不必然对应高点赞率。后续若增加评分模块，至少应拆分为：

- Reach：停留和平台分发潜力。
- Appreciation：点赞和审美认同。
- Utility：收藏、Prompt 复用和模板价值。
- Conversation：评论、投票和选择题参与。

第一版不实现预测，只保留人工评价维度和未来评分端口。

### 4.5 短周期连续实验

23 条作品集中在 2026-05-27 至 2026-06-19。更合理的创作策略是：发现母题、密集生成变体、保留赢家、基于赢家创建分支，然后更换视觉容器，而不是长期固守单一 Prompt。

## 5. 方案选择

### 5.1 对比过的路线

1. Prompt 模板工厂：最快，但容易收敛成现有作品复刻器。
2. 模块化创意实验室：以内容基因组合创意，兼顾可控性、发散能力和未来扩展。
3. Agent 创意工作室：发散强，但第一版成本高、不可控，难以定位失败原因。

### 5.2 选定方案

采用“模块化创意实验室”。第一版服务单用户、本地运行，以人工筛选作为最终决策点。趋势、评分、发布、Analytics 回流和 Agent 编排均通过端口预留，不提前实现。

## 6. 总体架构

```text
┌──────────────────────────────────────────────────────────────┐
│ React 本地 Web UI                                            │
│ 项目 / 灵感库 / 概念板 / 批量计划 / 生成画布 / 导出          │
└──────────────────────────────┬───────────────────────────────┘
                               │ HTTP + SSE/WebSocket
┌──────────────────────────────▼───────────────────────────────┐
│ FastAPI 本地服务                                             │
│ ExperimentService（事务与工作流编排）                        │
│ CreativeEngine | PromptCompiler | JobRunner | AssetService   │
│ ConceptProvider | ProviderRegistry | QualityChecks | Export  │
└──────────────┬───────────────────┬───────────────────────────┘
               │                   │
┌──────────────▼──────────┐  ┌─────▼───────────────────────────┐
│ SQLite                  │  │ 本地文件系统                    │
│ 项目、规格、任务、谱系  │  │ 原图、缩略图、导出作品包      │
└─────────────────────────┘  └─────────────────────────────────┘
                               │
                    ┌──────────▼──────────┐
                    │ ImageProvider 适配器│
                    │ OpenAI/Gemini/Flux… │
                    └─────────────────────┘
```

### 6.1 架构原则

- 本地优先：图片、数据库和密钥默认不离开本机，除模型 API 请求外。
- 单体优先：第一版使用一个 FastAPI 服务和进程内队列，不拆微服务。
- 模型解耦：创意规格与供应商 Prompt 分离。
- 谱系优先：所有有价值的图片都可回答“如何生成、由何变来”。
- 人工决策：机器负责发散、执行、排序和提示，用户负责审美判断。
- 渐进扩展：未来能力通过清晰端口接入，而非侵入核心流程。
- 本地边界：FastAPI 仅监听 loopback，严格限制 Origin，所有文件访问限定在受管数据根目录。

## 7. 内容基因与创意规格

### 7.1 六类视觉基因

- `subject`：IP 角色、原创人物、萌宠、产品、建筑、自然、抽象概念。
- `world`：现实日常、历史时代、未来都市、神话、灾难、微缩世界。
- `style`：摄影、版画、水彩、像素、定格、广告、科学图谱等。
- `composition`：极近景、虫视、POV、对称、群像、分镜、陈列、海报。
- `material_light`：胶片、VHS、纸张、玻璃、金属、霓虹、柔光、单色。
- `container`：扑克牌、杂志、档案卡、菜单、票根、地图、包装、壁纸组。

### 7.2 四类传播基因

- `familiarity`：受众已知的人物、场景或文化符号。
- `contrast`：熟悉主体进入意外但协调的视觉容器。
- `series_mechanic`：角色替换、风格对照、专辑、连续实验。
- `participation_hook`：Prompt、投票、选择题、可复用模板。

### 7.3 三档发散半径

每次默认生成 12 个概念候选：

- 4 个保守候选：固定已验证机制，只替换人物、颜色或场景。
- 5 个邻近候选：保留传播机制，替换一至两个视觉维度。
- 3 个探索候选：保留目标受众情绪，跨题材重组视觉基因。

### 7.4 IdeaSpec

`IdeaSpec` 是模型无关的稳定中间层，至少包含：

```json
{
  "id": "idea_...",
  "experiment_id": "exp_...",
  "title": "城市地标的古代航海图",
  "intent": "用熟悉城市制造历史重解释的惊喜",
  "audience": ["设计爱好者", "旅行用户"],
  "emotion": ["惊喜", "收藏欲"],
  "genes": {
    "subject": {},
    "world": {},
    "style": {},
    "composition": {},
    "material_light": {},
    "container": {}
  },
  "distribution_mechanics": {
    "familiarity": {},
    "contrast": {},
    "series_mechanic": {},
    "participation_hook": {}
  },
  "constraints": [],
  "divergence": "adjacent",
  "idea_id": "idea_...",
  "revision_id": "idea_rev_...",
  "previous_revision_id": null,
  "branch_parent_revision_id": null
}
```

`idea_id` 表示逻辑创意身份，`revision_id` 表示不可变版本。普通编辑通过 `previous_revision_id` 串联版本；从某个候选或资产发散的新创意使用新的 `idea_id`，并通过 `branch_parent_revision_id` 指向分支来源。`PromptRevision` 和 `generation_job` 必须引用具体 `idea_revision_id`，不得只引用逻辑 `idea_id`。

## 8. 核心工作流

### 8.1 创建实验

输入一句话 Brief、可选参考图、目标受众、期望情绪、平台比例和软预算提示。平台比例默认使用 `9:16`（X 竖版图片）；用户可显式改用其他比例。MVP 固定生成 12 个候选，不开放候选数量配置。创建 `Project` 与 `Experiment`。

### 8.2 概念板

`CreativeEngine` 生成 12 个 `IdeaSpec`。用户可以：

- 锁定某个基因并重新发散其余基因。
- 直接编辑主体、风格、构图和传播机制。
- 收藏、淘汰或复制候选。
- 从任一候选创建子分支。

### 8.3 批量计划

用户为所选概念指定模型、尺寸、每概念变体数和可选参考图。系统展示：

- 总任务数。
- 预计成本或未知成本提示。预算仅用于提示，不阻断提交；成本未知或预计超出时必须显式确认。
- 每个模型的能力差异和降级项。
- 编译后的 Prompt 预览。

### 8.4 生成画布

画布展示任务的实时状态和生成结果，支持网格与并排比较。操作包括收藏、淘汰、重试、重新编译 Prompt、下载，以及从赢家创建“只改一个维度”的分支。裁切与放大延后。

### 8.5 导出作品包

导出目录包含：

- 原始图片和选定的平台尺寸版本。
- 最终 Prompt 与模型参数。
- 候选 X 文案。
- IdeaSpec、实验说明和谱系元数据 JSON。

第一版不调用 X 发布接口。

## 9. 核心模块与接口

### 9.0 ExperimentService

职责：作为薄应用服务维护事务边界和五步工作流编排，包括项目/灵感 CRUD、概念生成、批次创建、Prompt 编译、任务持久化、质量检查触发和导出。它不执行供应商 I/O；`JobRunner` 只消费已经持久化的 job。

### 9.1 CreativeEngine

职责：将 Brief、灵感和历史人工偏好转为结构化候选。MVP 通过一个 `ConceptProvider` 调用固定 LLM，并对返回 JSON 做 schema 校验。校验失败时允许一次结构修复和一次完整重试；之后向用户展示错误，不静默降级为任意文本。

```python
generate_concepts(brief, inspirations, policy) -> list[IdeaSpec]
branch_concept(parent, locked_genes, mutation_policy) -> list[IdeaSpec]
```

`ConceptProvider` 负责结构化 LLM 调用、超时、错误分类、token/成本记录和供应商密钥。它与图像 `ImageProvider` 分离，MVP 不为多个创意 LLM 过度抽象。

### 9.2 PromptCompiler

职责：根据 `IdeaSpec` 和模型能力生成供应商专用请求，不承担任务执行。

```python
compile(idea_spec, provider_capabilities, references) -> CompiledPrompt
```

### 9.3 ImageProvider

所有图像模型必须满足统一契约。同步与异步结果使用判别联合表达：

```python
capabilities() -> ProviderCapabilities
estimate(request) -> CostEstimate | UnknownEstimate
submit(request, idempotency_key=None) -> Completed(raw_result) | Pending(provider_job_id, poll_after) | Failed(error, retryable, acceptance)
poll(provider_job_id) -> Pending(poll_after) | Completed(raw_result) | Failed(error, retryable, acceptance="accepted")
cancel(provider_job_id) -> CancelResult
normalize(raw_result) -> ProviderResult
```

能力对象描述 `execution_mode`、`supports_cancel`、`supports_idempotency_key`、`max_outputs`、尺寸、参考图数量、编辑模式、负面提示词、种子和内容策略等差异。`Completed` 既可由 `submit` 直接返回，也可由 `poll` 返回。`Failed.acceptance` 取 `rejected`、`accepted` 或 `unknown`：只有 `unknown` 进入人工确认路径；确定性拒绝按 `retryable` 进入 `retry_wait` 或 `failed`。Provider 负责在临时下载 URL 过期前把结果流式写入受管临时目录；`AssetService` 完成校验后原子移动。取消与完成发生竞态时，以供应商最终状态为准。上层不得通过供应商名称分支业务逻辑。

### 9.4 JobRunner

职责：维护并发、重试、超时、取消和应用重启恢复。它只执行已持久化的单输出 job，不承担领域编排。第一版使用进程内 worker 和 SQLite 持久状态，不引入 Redis/Celery。

`ProviderRegistry` 仅负责按配置查找 `ConceptProvider`/`ImageProvider` 并暴露能力，不创建任务、不编排工作流。

### 9.5 AssetService

职责：保存原图、缩略图、哈希、尺寸、MIME、供应商元数据和父子谱系。导入参考图时复制到受管目录并计算哈希，禁止依赖可被外部覆盖的原始路径。数据库只保存路径与元数据，不保存大二进制图片。

### 9.6 QualityChecks

职责：执行确定性技术检查和辅助性质量提示，不替代人工审美。

### 9.7 ExportService

职责：建立稳定、可重复的作品包目录结构，并写出图片、Prompt、文案和 JSON 元数据。

## 10. 最小数据模型

| 实体 | 关键字段 | 说明 |
|---|---|---|
| `projects` | id, name, created_at | 长期创作空间 |
| `experiments` | id, project_id, brief, status, soft_budget, budget_confirmed | 一轮创作目标 |
| `inspirations` | id, project_id, type, source, managed_path, sha256, notes | 受管参考图、链接或文字 |
| `genes` | id, category, name, payload, source | 可复用内容基因 |
| `concept_runs` | id, experiment_id, provider, state, prompt_version, token_usage, cost, error_code | 创意 LLM 调用与成本 |
| `ideas` | id, experiment_id, divergence, created_at | 逻辑创意身份 |
| `idea_revisions` | id, idea_id, previous_revision_id, branch_parent_revision_id, revision_no, payload | 不可变模型无关规格版本 |
| `prompt_revisions` | id, idea_revision_id, provider, version, payload | 引用具体创意版本的编译结果 |
| `generation_batches` | id, experiment_id, state, total_jobs, created_at | 批次及派生状态 |
| `generation_jobs` | id, batch_id, idea_revision_id, prompt_id, provider, state, request_key, cancel_requested_at, final_error | 一个逻辑期望输出 |
| `job_attempts` | id, job_id, attempt_no, state, provider_job_id, provider_idempotency_key, submitted_at, next_retry_at, heartbeat_at, error_code | 每次外部调用记录 |
| `job_inputs` | id, job_id, input_type, input_id, role, sha256 | 多参考输入与完整谱系边 |
| `assets` | id, job_id, parent_asset_id, output_index, path, sha256, metadata | 图片及便捷主父级 |
| `evaluations` | id, asset_id, dimensions, labels, notes | 人工评价与机器提示 |
| `exports` | id, experiment_id, path, manifest, created_at | 作品包记录 |

`payload` 和 `metadata` 使用版本化 JSON；稳定查询字段保持关系型列，避免把所有状态塞入 JSON。至少建立 `UNIQUE(generation_jobs.request_key)` 与 `UNIQUE(job_attempts.job_id, job_attempts.attempt_no)`。MVP 定义一条 `generation_job` 对应一个期望输出；多个变体拆为多个 job，并要求适配器以 `output_count=1` 提交。只支持批量请求且不能映射单输出的供应商不进入 MVP。

## 11. 任务状态与失败恢复

### 11.1 状态机

```text
queued -> submitting -> running -> succeeded
             |   |          |
             |   |          +-> retry_wait -> submitting
             |   |          +-> failed
             |   +-> succeeded / failed / retry_wait
             +-> unknown
queued -> cancelled
running -> cancelled（仅供应商明确确认）
```

`submitting` 可因同步结果直接进入 `succeeded`，因确定性错误进入 `failed` 或 `retry_wait`，仅在受理状态不可知时进入 `unknown`。

取消操作先只写 `cancel_requested_at`。尚未提交的 `queued` 可直接取消；`submitting` 无法确认远端受理时进入 `unknown`；`running` 只有在供应商明确确认取消后进入 `cancelled`。供应商不支持取消或取消竞态未确认时继续轮询，最终按远端结果进入 `succeeded`、`failed` 或 `cancelled`。

批次状态不单独人工修改，而是按以下互斥优先级从子 job 派生：任一 `unknown` 为 `attention_required`；否则任一非终态为 `running`；全部 `succeeded` 为 `succeeded`；至少一个 `succeeded` 且存在其他终态为 `partial`；全部 `cancelled` 为 `cancelled`；无成功且至少一个 `failed` 为 `failed`。

`unknown` 不自动迁移。人工或供应商查询确认后，可转为 `running`/`succeeded`/`failed`；只有用户明确确认供应商未受理时，才可创建新 attempt。

### 11.2 重试分类

- 可重试：HTTP 429、连接超时、临时网络错误、部分 5xx。
- 不可重试：鉴权失败、余额不足、无效参数、明确内容拒绝。
- 重试使用指数退避和随机抖动，并尊重供应商 `Retry-After`。
- 每个供应商配置独立并发限制。

### 11.3 幂等与部分成功

- 提交前生成稳定 `request_key`。支持供应商原生幂等键时，将其作为 `provider_idempotency_key` 传递。
- 提交前先持久化 `submitting` attempt；获得供应商 ID 或同步结果后再更新状态。
- 若供应商已受理但应用在保存结果前崩溃，且供应商不支持幂等查询，attempt 进入 `unknown`，禁止自动重提，要求查询供应商后台或由用户确认。
- 批次状态由子任务聚合；单张失败不回滚已成功图片。
- “重试失败项”只创建失败任务的新 attempt。
- 应用启动时扫描 `submitting`、`running`、`retry_wait` 和 `unknown`；可查询的先查询供应商状态，不可确认的保持 `unknown`。

## 12. 质量控制

质量控制分为阻断性技术验证和辅助性标注：

1. 阻断性技术验证：文件不可读、实际类型不支持、尺寸为零、文件损坏。失败资产不进入正常画布和导出。
2. 辅助性技术标注：比例偏差、透明度、近似重复图。
3. 可选视觉标注：肢体、面部、文字乱码、穿模、异常裁切。
4. 可选 Brief/安全标注：主体和构图一致性、NSFW、年龄风险、商标与敏感内容。
5. 人工审美：惊喜度、分享欲、系列潜力和是否值得发布。

MVP 必须实现第 1-2 层；第 3-4 层可作为非阻塞辅助标签延后。辅助检查超时或不可用不得影响已生成资产。系统不得因为非确定性评分自动删除图片。

## 13. 密钥、隐私与合规

- API 密钥存入系统 Keychain 或本地环境变量，不写入 SQLite、日志或导出包。
- 参考图在发送给模型前显示目标供应商，并记录是否包含人物或受限素材。
- 日志默认不记录完整 Prompt 中可能包含的敏感信息；支持调试模式显式开启。
- 对 IP、商标、真人肖像和年龄不确定人物显示风险标签，最终使用责任由用户确认。
- 后续若接入 X，只使用官方 API，不使用浏览器自动化执行发布、互动或批量操作。
- FastAPI 仅监听 `127.0.0.1`/`::1`，只允许配置的本地 UI Origin；状态变更接口要求同源并拒绝宽泛 CORS。
- 导入、下载与导出路径必须规范化并限制在受管数据根目录；远程下载设置大小、重定向、内容类型和超时上限，按文件内容复核 MIME，防止路径穿越和图片解压炸弹。
- 日志使用统一 secret redaction，供应商异常对象不得原样序列化。

## 14. 测试策略

### 14.1 单元测试

- 内容基因组合和三档发散数量。
- 锁定基因后的变异行为。
- Prompt 编译和能力降级。
- 成本估算与预算校验。
- 任务状态迁移、重试分类和幂等键。
- `submitting` 后、持久化供应商 ID 前崩溃时进入 `unknown`，且不会自动重提。
- 导出 manifest 稳定性。

### 14.2 Provider 契约测试

每个 `ImageProvider` 使用固定响应样本测试：同步完成、异步轮询、临时 URL 下载、取消不支持、取消竞态、限流、内容拒绝、超时和结果规范化。

真实供应商冒烟测试需显式开启并设置低预算，不进入默认测试套件。

### 14.3 集成测试

- SQLite 迁移与事务。
- 图片写入、缩略图、哈希和路径恢复。
- 应用重启后的未完成任务恢复。
- 批次部分成功和失败项重试。
- 单 job 单输出和批次派生状态。
- IdeaSpec -> PromptRevision -> Job -> Asset 谱系完整性。
- 多参考输入哈希、不可变 revision 与受管文件恢复。
- 普通编辑链与跨创意分支链相互独立，job 固定引用具体 revision。
- QualityChecks 超时、误报和不可用不会阻止合法资产进入画布或导出。

### 14.4 端到端测试

覆盖主路径：创建实验 -> 生成概念 -> 编辑并锁定基因 -> 创建批次 -> 使用假 Provider 生成 -> 收藏 -> 创建分支 -> 导出。

随机生成图片不做像素级快照。视觉回归仅用于稳定 UI 组件和布局。

## 15. MVP 范围

### 15.1 必须实现

- 项目和实验管理。
- 本地灵感库和参考图导入。
- 内容基因编辑器。
- 三档 12 候选概念板。
- `IdeaSpec` 与 Prompt 编译。
- 一个真实图像 Provider 和一个严格遵循契约的 Fake Provider，先完成纵向闭环；第二个真实 Provider 是后续抽象验收里程碑，不阻塞首个可用版本。
- 批量任务、成本提示、重试、取消和恢复。
- 生成画布、人工评价和谱系分支。
- 作品包导出。
- 阻断性技术验证与基础辅助技术标注。

### 15.2 明确延后

- 自动趋势研究。
- 基于 Analytics 的机器学习评分。
- X 发布与排期。
- 多账号和多用户。
- 云端同步、支付和配额。
- 自主 Agent。

## 16. 演进路线

### V1：Creative Copilot

实现本文定义的本地创作副驾驶。

### V2：Growth Loop

引入可授权的趋势源、X Analytics 导入、多目标评分、发布前审批、官方 API 发布和表现回流。核心新增端口：

- `TrendSource`
- `PerformanceImporter`
- `ContentScorer`
- `Publisher`

### V3：Autonomous Studio

在预算、合规、审计和停止开关约束下引入 Agent 编排与自动排期。V3 不应绕过 V2 的审批、指标和审计基础。

## 17. 待实施计划确定的事项

- 首个真实 ImageProvider 的具体选择。
- 本地密钥存储在目标操作系统上的实现方式。
- React 组件库和画布交互方案。
- FastAPI 依赖管理、数据库迁移和本地启动方式。
- 第二个真实 ImageProvider 的选择与抽象验收时点。

这些事项不改变总体设计，可在实施计划阶段根据当前 API、成本与开发环境确定。

## 18. 参考资料

- X View Counts：https://help.x.com/en/using-x/view-counts
- X API Metrics：https://docs.x.com/x-api/fundamentals/metrics
- X Developer Guidelines：https://docs.x.com/developer-guidelines
