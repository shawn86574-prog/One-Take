# MiniMax H3 动作采集 / 人物替换（RV2V）本地落地说明

> 用途：把“动作采集 + 人物替换（换人 / Recast / 舞蹈替换）”落到本机 ComfyUI 的固定工作流与固定参数上。
> 上游方法：B 站 `BV1RHnE6YEzi`（啦啦啦的小黄瓜，MiniMaxH3 人物替换教程）；工作流基于官方导演台示例 `minimax_h3_director_rv2v.json`。
> 核验日期：2026-12-11。模型名与节点参数以本机实际下拉为准。

## 1. 本机资产

| 项 | 值 |
|---|---|
| 工作流 | `user/default/workflows/MiniMaxH3_人物替换_导演台rv2v.json` |
| 节点包 | `custom_nodes/ComfyUI_MiniMaxH3_Director`（`MiniMaxH3Director`） |
| UNET | `diffusion_models/H3/minimax_h3_ref2va_pruned_int8_convrot.safetensors` |
| 文本编码器 | `text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`（type=`minimax`） |
| 视频 VAE | `vae/minimax_h3_video_vae_fp16.safetensors` |
| 音频 VAE | `vae/minimax_h3_audio_vae_fp32.safetensors` |
| 输出 | 视频 + 原生音频（24 fps） |

## 2. 节点参数（与示例工作流一致）

- `task_type`：`rv2v — 参考素材改视频(Reference Video Edit)`
- `cfg`：1.0；`steps`：25；`sampler`：`res_multistep`；`scheduler`：`simple`
- `shift_video`：12.0；`shift_audio`：3.0
- `frame_rate`：24；`width/height`：864×480（首采）；`ref_max_size`：864
- `total_frames`：124（≈5 s）；超过 5 s 用导演台时间线分段
- `clear_vram_between_segments`：true；`export_source_images`：false
- 注意：导演台节点是“段采样”结构，改时长/分辨率优先改时间线数据或节点面板，不要手改 `timeline_data` JSON 之外的隐藏字段。

## 3. 输入要求

- `<Video 1>` 源视频：动作完整、主体清晰、镜头稳定；4–15 s（官方能力边界），24 fps 最佳；不要提前裁掉关键动作起止。
- `<Picture 1>` 替换人物：单人、正面或 3/4 侧、光线均匀、五官清晰、服装完整；不要拼图、多人、遮挡。
- 多人替换：每人一张 `<Picture N>`，并在提示词里写清“左→右”的映射；人物外形相近时必须在 `subject_definitions` 逐人区分可见特征。
- 源视频自带音轨：默认沿用；如需重配 BGM/对白，先明确音频策略再改工作流。

## 4. 运行步骤

1. 打开工作流，`Load Video` 上传 `<Video 1>`，`Load Image` 上传 `<Picture 1>`。
2. 在导演台 `global_prompt` 写入六段式 H3 Ref2VA 提示词（见 `references/ref/REF-18-action-character-replacement.md` 模板）。
3. 首采确认：864×480、124 帧、25 步；先小样看身份与动作是否都成立。
4. 身份不稳：优先补参考图质量与 `subject_definitions` 描述，不要先加步数。
5. 动作被改写：在 `retention_analysis` 明确 `<Video 1>` 动作/运镜为 `fully_preserved`，并在 `detailed_description` 按原视频节拍逐段写动作。
6. 输出后做 QC：身份一致性、动作保留、手部/面部、音画同步、构图连续性。

## 5. 本机未配置的可选项

- “二采加速”（`minimax_h3_ref2va_pruned_w4a8_mixed` + turbo LoRA + latent upscaler）：本机缺这 4 个权重，未部署。需要高分辨率二采时先补模型，再导入导演台仓库的 `minimax_h3_director_二采_加速.json`。
- 低内存“有限分段采样”节点：本机节点包中未发现同名节点；长视频请用导演台自带分段（`timeline_data.segments`）控制显存。

## 6. 与提示词技能的关系

- 官方可移植提示词 Skill 已安装：`~/.trae-cn/skills/h3-prompt-writing/`（`SKILL.md` + `references/ref-en.txt` + `references/base-en.txt`）。
- 本技能内留档：`references/minimax-h3/h3-prompt-writing-SKILL.md`、`h3-ref-guide-en.txt`、`h3-base-guide-en.txt`。
- 人物替换提示词必须用 Full-Reference（Ref2VA）六段结构，不要退回 Base 三字段结构。
