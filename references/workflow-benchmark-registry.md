# 分类型流程效能注册表

本文件是跨项目迭代索引，不是项目原始日志。只登记有项目证据、质量门和统一效能口径的流程；未复核数据不得写成“最优”。

## 状态定义

- `candidate`：单次项目或少量实验成功，待复现；
- `validated`：至少两个独立项目或同项目可复现实验，质量与耗时稳定；
- `preferred`：在可比条件下质量和综合效率稳定占优，并经用户或明确验收数据确认；
- `deprecated`：模型、驱动、工作流或需求变化后不再推荐，保留作历史证据。

## 可比条件

比较前必须核对：影片类型、目标时长、分辨率、帧率、模型与 graph、参考素材数量、GPU 配置、配音/字幕/混音范围、质量门和 `T` 口径。条件不同只能参考，不能直接排名。

效能分统一使用：

```text
E_raw = (GPU0_work_seconds × 0.5 + GPU1_work_seconds × 0.5) / T_seconds
```

P0 未关闭、证据不完整或最终未交付时，`E_valid = not_rankable / blocked_by_P0`。原始分仍保留，但不参与优质流程排名。

## 流程总表

| 类型 | 流程 / 模型 / 规格 | 样本数 | 质量状态 | E_raw / 区间 | T 中位数 | 主要瓶颈 | 状态 | 最近验证 | 证据 |
|---|---|---:|---|---|---|---|---|---|---|
| 武打 | 暂无经跨项目复核的 preferred 流程 | — | — | — | — | — | — | — | — |
| 对白剧情 | 暂无经跨项目复核的 preferred 流程 | — | — | — | — | — | — | — | — |
| 回忆抒情 | 暂无经跨项目复核的 preferred 流程 | — | — | — | — | — | — | — | — |
| 广告 / MV / 预告（剑戟混合） | SEG18 22 节点内嵌 API 图，1024×576/158 帧，er_sde，14 档 sigma，TP2；短切/变速后期，日语神经配音＋外部 ASS | 1 项目，14 新镜＋3 重试 | 技术 QC PASS；武器连续性仅所选区间，用户艺术终审 pending | not_computable | 1 个项目，不作中位数 | 断点/对账/收集器缺陷与武器返工 | candidate | 2026-12-06 | 项目 `最后一剑_预告片_v07/delivery_technical.json`（本地证据） |
| 动画 / 数字人口播 | 按实际项目拆分，不共用默认结论 | — | — | — | — | — | — | — | — |

## 单条流程卡

```text
workflow_id：
film_type / subtype：
generation_path：
model / workflow / graph_version：
resolution / fps / target_duration：
gpu_lane / device_mapping：
asset_preparation：
role_dependency_and_parallelism：
editing / audio / subtitle_path：
sample_count / project_ids：
quality_gate / P0 / user_final_status：
E_raw_median / E_raw_range / E_valid：
T_median / T_elapsed_or_active：
first_pass_rate / retry_rate：
queue_wait / cold_start / gateway_switch：
accepted_gpu_ratio：
critical_path：
best_for：
not_suitable_for：
known_failure_modes：
next_experiment：
status：candidate / validated / preferred / deprecated
last_verified_at：
evidence_links（项目内相对位置或脱敏报告）：
```

## 迭代规则

1. 项目交付后由效能审计 Agent 提交流程卡，总导演核对，质量审核确认质量状态。
2. 同类型新增样本追加统计，不覆盖历史；模型或工作流版本变化时另开流程卡。
3. 若新流程疑似优于现有 `preferred`，先做同规格 A/B 或小规模验证，再替换推荐。
4. 每次只把已验证的结论写入默认推荐；未验证建议保留在 `next_experiment`。
5. 网关调整建议不直接改本注册表为“已收益”，必须等调整后有前后对照数据。
6. 不在本表写入令牌、完整私有日志、声音样本路径、未公开剧本或其他项目的敏感内容。
