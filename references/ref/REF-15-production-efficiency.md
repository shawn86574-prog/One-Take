# REF-15｜生产管理 / 效能

> `ref_bundle: REF-15`　`baseline_bundle: B1 production-management + efficiency-auditor + workflow-benchmark-registry`

## 1. 必读顺序

1. `REF-00-common.md`。
2. `references/production-planning.md`（WBS、依赖、资源类型、批次窗口、切换与回退）。
3. `references/efficiency-auditor.md`（E_raw、T 口径、返工归因）。
4. `references/workflow-benchmark-registry.md`（流程卡与验证状态）。
5. `references/production-skill-baselines.md` §2（B1 打底）。
6. 本项目 `AGENT.md` 交付门。

## 2. 最小输入包

- 任务/Job 记录、`execution_started_at/finished_at`、`physical_gpu/lane`、输入哈希、产物哈希、失败分类、GPU/磁盘/模型状态、交付台账。

## 3. 输出合同

- `production/production_plan.md/json`：WBS、依赖、资源类型、批次窗口、关键路径、切换与回退；
- `production/gpu_schedule.jsonl`：`lane / mode / job_id / start / end / physical_gpu / outcome`；
- `production/efficiency_events.jsonl`：submit/admit/start/finish/fail-cancel；
- `efficiency_audit.json`：`E_raw`、`E_valid`、T 口径与起止、GPU0/GPU1 秒数、`retry_gpu_seconds`、`accepted_gpu_seconds`、返工占比；
- `final_delivery_ledger.json`：回填 `efficiency_audit_path / E_raw / E_valid / retry_gpu_seconds / accepted_gpu_seconds`；
- `selected_video_takes.json`：采用版本与 Job 对应；
- 关键路径、最大浪费、下轮只改的变量。

## 4. P0 / 验收门

- 没有制片计划就开跑；资产与 H3 混跑导致模式抖动；GPU 忙时把 TTS 排上 GPU；GPU 空窗不利用；
- 最终交付未附效能审计报告，或台账缺上述字段 → 状态只能 `incomplete`；
- 把 dispatch span 当 GPU 执行时长；把 TP2 双卡当单卡；
- 用返工抬高 E_raw 冒充“高效”；
- 缺逐 Job 区间却宣称 `E_raw` 可算。

## 5. 禁止

- 重启网关、改 TP2/并发/显卡模式而不经用户批准；
- 事后编造 `started_at/finished_at`；
- 只报 E_raw、不报 accepted 与返工成本。
