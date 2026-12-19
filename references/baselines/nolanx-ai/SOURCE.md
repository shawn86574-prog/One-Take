# Source｜nolanx.ai（B4）

- **上游**：https://github.com/nolanx-ai/nolanx.ai
- **许可证**：MIT（见本目录 `LICENSE`，Copyright (c) 2026 NolanX）
- **审计日期**：2026-12-06
- **审计 commit**：`595d86364377f654e24ddf2c9e875496d85e8246`
- **状态**：`VENDORED`（全部 20 个 `SKILL.md`，原样复制）

## 已本地化文件

`.nolanx/skills/` 下全部 20 个 `SKILL.md`：

- `action-choreography-camera-logic`（动作/打斗的机位逻辑与地理可读性）
- `cinema-studio-lens-look`（镜头/影调）
- `cinematic-hit-marking-action-director`（打击点/动作导演）
- `cinematic-story-architecture`（电影故事结构）
- `commercial-ad-psychology`（广告心理）
- `continuity-editing-axis-match`（轴线、180° 规则、动作匹配、剪辑连续性）
- `dialogue-performance-blocking`（对白表演、走位、口型节拍）
- `director-visual-language`（导演视觉语言）
- `environment-scene-extraction-bible`（场景抽取圣经）
- `lighting-continuity-design`（灯光连续性）
- `long-form-continuity-bible`（长篇连续性圣经）
- `modular-film-prompt-bible`（模块化电影提示词圣经）
- `reference-driven-video-prompting`（参考驱动视频提示词）
- `scene-blocking-and-staging`（走位与场面调度）
- `screenplay-fountain-format`（Fountain 剧本格式）
- `sd2-pe`（分镜/提示词相关）
- `short-drama-hook-engineering`（短剧钩子）
- `shot-size-and-angle-language`（景别与角度语言）
- `storyboard-shot-design`（分镜镜头设计）
- `world-asset-identity-lock`（角色/道具/场景身份锁定）

## 未本地化

- 仓库其余工程代码、部署配置与模型调用代码未复制。
- 未执行任何脚本或服务；未安装为可调用 Skill。

## 校验方法

本目录为 `.nolanx/skills/` 的镜像（去掉 `.nolanx/skills/` 前缀）。可用 `git -C <clone> show <commit>:.nolanx/skills/<name>/SKILL.md` 逐字比对。
