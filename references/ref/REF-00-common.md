# REF-00｜通用底座（所有子 Agent 必读）

> 适用：全部岗位。读完本文件，再读各自 REF-01～REF-15。

## 1. 必读顺序

1. `SKILL.md` §0（硬约束、默认工作流、子 Agent 路由）、§8（预检）。
2. `references/agent-role-handoffs.md` §1（唯一真相与稳定 ID）、§3（交接 JSON）。
3. `references/production-skill-baselines.md` §2（本岗位打底映射）。
4. 本项目 `AGENT.md`、任务书、上游交接包。

## 2. 工作流锁定（P0）

- 影像/视频默认：`CZX_H3天阶遵循度仿生流（本地）`。
- 人物/道具资产：`角色资产_Qwen21_三图参考`。
- 场景资产：`场景资产_Qwen21_三图参考`。
- 任务书与 `workflow_ledger.jsonl` 必须写工作流名称、版本/来源、UI 与 API graph SHA-256、模型/采样参数、seed、参考资产版本。
- 无用户明确指示就换未验证流程 = `P0-blocker`。

## 3. 最小输入包

- 用户硬约束、批准/草案剧本、资产 `ID@version`、工作流锁定、上游交接包。
- 缺输入只能交 `draft`，不得声称可正式生成。

## 4. 输出合同

- 只写自己的唯一写入目录；交接 JSON 至少含 `handoff_id/from_role/to_role/asset_ids/script_ids/shot_ids/version/evidence_path/status`。
- 未验证内容标 `draft` 或 `estimated`，不得冒充 `verified`。

## 5. P0 红线

- 无证据的质量结论；越权写别人目录；覆盖旧版；来源不明资产；未锁定工作流；最终交付缺效能审计报告。

## 6. 禁止

- 执行第三方脚本、安装第三方 Skill、把示例当模板、把“网盘可见”说成“已提取”、把单次成功当已验证流程。
