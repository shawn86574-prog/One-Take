# 制片计划模板｜Production Plan

> 规则见 `references/production-planning.md`。没有本计划，不得开跑。

## 1. 项目

```text
project_id：
script_rev：
shot_count：
asset_count：人物 / 场景 / 道具 / 关键帧
audio_lines：
delivery_deadline：
```

## 2. WBS 与依赖

| WBS | 任务 | 依赖 | 资源类型 | 预计时长 | 关键路径 | 备注 |
|---|---|---|---|---|---|---|
| A1 | 人物资产 | 脚本锁定 | SINGLE_CARD | | 是 | 可拆到两卡 |
| A2 | 场景资产 | 脚本锁定 | SINGLE_CARD | | 是 | 色温统一 |
| A3 | 道具资产 | 脚本锁定 | SINGLE_CARD | | 是 | |
| K1 | 关键帧 | A1–A3 | SINGLE_CARD | | 是 | |
| H1 | H3 镜头批 | K1 | TP2 | | 是 | 一次一条 |
| S1 | TTS/ASR | 台词锁定 | CPU | | 否 | GPU 忙时 CPU |
| E1 | 剪辑/QC | H1 | CPU | | 是 | 与收集重叠 |
| D1 | 交付审计 | E1 | CPU | | 是 | 附效能报告 |

## 3. 批次窗口

```text
资产单卡窗口：
  card0：任务 / 预计 / output_root
  card2：任务 / 预计 / output_root
TP2 窗口：
  H3 任务数 / 预计 / 一次一条
CPU 并行窗口：
  TTS / ASR / 混音 / 剪辑 / QC
切换点：
  资产单卡 → TP2：排空条件、preflight、回退
  TP2 → 空窗：故障或等待时的声音 GPU/资产重试
```

## 4. 关键路径与墙钟

```text
关键路径：
预计总墙钟：
每卡任务数：
预计 GPU 占用：
预计 CPU 占用：
模式切换次数与 switch_time：
```

## 5. 回退

```text
OOM：
单条 H3 失败：
TP2 退化：
网关异常：
回退动作：停批、排空、恢复上一模式、记录证据
```

## 6. actual vs plan

| 任务 | 计划 start | 实际 start | 计划 end | 实际 end | 偏差 | 原因 |
|---|---|---|---|---|---|---|

## 7. 自检

- [ ] 资产按数量分到两张单卡；
- [ ] H3 集中在 TP2 窗口，一次一条；
- [ ] 声音在 GPU 忙时排 CPU；
- [ ] GPU 空窗有利用计划；
- [ ] 切换有排空、preflight、回退；
- [ ] 有 actual vs plan 复盘位。
