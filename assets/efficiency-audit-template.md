# 效能审计报告模板

> **交付门**：本报告是最终交付的强制附件。交付台账必须回填 `efficiency_audit_path`、`E_raw`、`E_valid`、`retry_gpu_seconds`、`accepted_gpu_seconds`；缺少本报告时交付状态只能记 `incomplete`，不得标记 `delivered`。

> 项目：  
> 统计区间：`T_start → T_end`  
> 时区 / 口径：`T_elapsed / T_active`  
> 证据完整度：`complete / partial / estimated`  
> 质量状态：`no_open_P0 / blocked_by_P0 / unknown`  
> 交付台账回填：`efficiency_audit_path = ____`

## ⚠️ 需要用户协调的显卡调度调整

无 / 逐项列出：建议、证据、预期收益、影响范围、风险与回退、需要用户决定的事项。

## 1. 效能分

```text
GPU0 工作总时长：____ 秒
GPU1 工作总时长：____ 秒
项目开展总时长 T：____ 秒

E_raw = (GPU0 × 0.5 + GPU1 × 0.5) / T = ____ = ____%
E_valid = rankable / not_rankable / blocked_by_P0
```

- 未使用槽位及原因：
- 物理 GPU 与逻辑设备映射：
- 估算区间、采样间隔和误差：
- 有效产物 GPU 时间占比（可选，单独报告）：

## 2. 时间去向

| 类别 | 时长 | 占 T 比例 | 对应 Job / 证据 | 说明 |
|---|---:|---:|---|---|
| 有效 GPU 执行 |  |  |  |  |
| 失败/返工 GPU 执行 |  |  |  |  |
| 模型加载/通道冷启动 |  |  |  |  |
| 显存/准入等待 |  |  |  |  |
| TP2/单卡切换 |  |  |  |  |
| CPU 编剧/资产/剪辑/混音/QC |  |  |  |  |
| 等待用户决策 |  |  |  |  |

## 3. 最终复盘

- 本次最有效的流程：
- 关键路径与实际并行收益：
- 最大弯路及浪费时长：
- 可避免原因：
- 下次只改的主要变量：
- 质量风险或 P0：
- 建议进入通用规则 / 类型 profile / 待实验的内容：

## 4. 类型流程卡

```text
film_type：
model_workflow：
resolution / duration / fps：
sample_count：
quality_gate：
E_raw：
T_median：
first_pass_rate：
retry_rate：
queue_wait / cold_start / switch_time：
critical_path：
parallel_roles：
best_for：
not_suitable_for：
status：candidate / validated / preferred / deprecated
evidence_links：
last_verified_at：
```

## 5. 原始 GPU 事件字段

`event_at、project_id、task_id、shot_id、run_id、job_id、attempt_id、prompt_id、physical_gpu、logical_device、lane、event_type、started_at、finished_at、seconds、execution_or_loaded_or_wait、outcome、accepted_output、evidence_source、estimated`

原始项目台账保存在项目目录，不把私有路径、令牌或完整日志写入公开 Skill。
