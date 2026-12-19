# Source｜ffmpeg-skill（B3）

- **上游**：https://github.com/kajisho5/ffmpeg-skill
- **许可证**：MIT（见本目录 `LICENSE`，Copyright (c) 2026 kajisho5）
- **审计日期**：2026-12-06
- **审计 commit**：`7d7c17b031631308c8a0aaefbd5b3e3211b62930`
- **状态**：`VENDORED`（仅 `SKILL.md`）

## 已本地化文件

- `SKILL.md`：41 个 FFmpeg 工具的请求路由、共享参数、probe→edit→verify 流程与安全检查。

## 未本地化

- `scripts/`、`references/flags.md`、MCP server 与插件配置未复制。
- 未执行任何脚本；实际使用前须单独审计命令与参数。

## 校验方法

`git -C <clone> show <commit>:SKILL.md` 可与本地文件逐字比对。上游为 136 MB 级仓库，本次使用 `--filter=blob:none --no-checkout` 稀疏克隆，只取该文件与 `LICENSE`。
