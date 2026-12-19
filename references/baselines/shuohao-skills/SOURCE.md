# Source｜shuohao-skills（B2）

- **上游**：https://github.com/eternityspring/shuohao-skills
- **许可证**：Apache-2.0（见本目录 `LICENSE` 与 `NOTICE`，Copyright 2026 烁皓）
- **审计日期**：2026-12-06
- **审计 commit**：`8af10e0ea1a550e4575666884f4deef780bf38ff`
- **状态**：`VENDORED`（选定 skill 的文本部分，原样复制）

## 已本地化文件

7 个中文短剧 skill 的 `SKILL.md`、`README.md` 与 `references/*.md`：

- `novel-outline`
- `novel-characters`
- `character-refs`
- `novel-art`
- `novel-script`
- `novel-staging`
- `novel-storyboard`（含 `h3-prompt.md`、`seedance-prompt.md`、`shot-writing.md`、`frame.md` 等）

## 未本地化

- 各 skill 的 `scripts/`（`.mjs`）未复制，未执行。
- `assets/` 二进制图片、`examples/`、`references/test-fixtures/` 未复制。
- 未安装为可调用 Skill，未运行 `selftest`。

## 校验方法

在本目录执行 `git -C <clone> show <commit>:skills/<name>/SKILL.md` 可与本地文件逐字比对。本地文件用 `diff` 与上游 clone 校验一致。
