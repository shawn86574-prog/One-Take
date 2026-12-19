# REF-18｜动作采集 / 人物替换（RV2V / Recast）

> 岗位：动作采集与人物替换导演（把源视频的表演、动作、运镜保留下来，把主体身份换成用户指定人物）。
> 适用：用户提到“人物替换 / 换人 / 动作采集 / 动作迁移 / 舞蹈替换 / Recast / 参考视频改人物 / RV2V”时，本 REF 为强制必读包。
> 上游：MiniMax H3 官方 `h3-prompt-writing` Skill（本技能 `references/minimax-h3/h3-ref-guide-en.txt` 为全文留档）+ 官方导演台 RV2V 工作流。

## 1. 必读顺序（缺一不可）

1. `REF-00-common.md`
2. `../minimax-h3/mode-routing.md`（确认走 Ref2VA 全参考，而不是 Base）
3. `../minimax-h3/ref2va-format.md`（六段结构与字段名）
4. `../minimax-h3/reference-manifest.md`（输入资产标签与保留策略）
5. `../minimax-h3/character-replacement-rv2v.md`（本机工作流、模型、参数）
6. `../minimax-h3/h3-ref-guide-en.txt` §1–§6（官方 Full-Reference 重写规范；长文，按需检索 `subject_definitions` / `retention_analysis` / `detailed_description`）
7. `../minimax-h3/action-scene-direction.md`（动作节拍与镜头强度）
8. `../multicamera-language.md` §6（源视频含多机位/正反打时）

## 2. 输入合同

任务书必须拿到：

| 输入 | 要求 | 缺失时 |
|---|---|---|
| 源视频 `<Video 1>` | 4–15 s、动作与镜头完整、主体清晰 | 追问或标注“时长/画质待确认”，不得编造 |
| 替换人物 `<Picture N>` | 单人、清晰、服装完整；多人逐人一张 | 追问；禁止用文字描述替代身份图 |
| 替换范围 | 单人 / 多人、左→右映射 | 追问；默认单人并声明假设 |
| 动作保留级别 | 全保留 / 保留节拍但允许风格化 | 默认 `fully_preserved` |
| 声音策略 | 沿用源音轨 / 重配 / 静音 | 默认沿用源音轨并写 `audio reuse` |
| 输出规格 | 时长、画幅、分辨率 | 默认 5 s、864×480、24 fps，首采通过后再二采 |

工作流事实：`user/default/workflows/MiniMaxH3_人物替换_导演台rv2v.json`，节点 `MiniMaxH3Director`，`task_type=rv2v — 参考素材改视频`，UNET `H3/minimax_h3_ref2va_pruned_int8_convrot.safetensors`，CLIP `qwen3vl_32b_minimax_h3_nvfp4_awq`，视频/音频 VAE `minimax_h3_video_vae_fp16` / `minimax_h3_audio_vae_fp32`，25 步、CFG 1.0、`res_multistep` + `simple`、shift 12/3。

## 3. 输出合同

1. **H3 Reference Manifest**：`<Video 1>`、`<Picture 1..N>`、按需 `<Subject N>`、`<Audio N>`；每项写媒介、语义角色、出现镜头、保留策略、继承属性、排除属性。
2. **最终英文提示词**：严格六段
   `subject_definitions` → `summary` → `retention_analysis` → `detailed_description` → `overall_soundscape` → `non_diegetic_music`。
3. **任务类型前缀**：视频被直接改写时写 `[video editing + reference generation]`；源音轨沿用再加 `+ audio reuse`。
4. **执行参数**：工作流文件、模型名、时长/帧数/分辨率、步数、CFG、shift、采样器、种子策略。
5. **QC 清单**：身份一致性、动作保留、手部/面部、音画同步、构图与光线连续性、是否出现原视频人物残留。

## 4. 提示词 P0 规则

- `subject_definitions` 必须先定义 `<Picture 1>` 的身份特征（脸型、发型、肤色、体型、服装、配饰），再在 `summary` 与各段引用同一标签；全篇不得换标签含义。
- `<Video 1>` 若只提供动作/运镜/剪辑结构，其保留策略写 `weak_reference` 或 `fully_preserved`（按实际保留的内容定义），并在 `retention_analysis` 明确“保留的是动作/运镜，不是原人物身份”。
- 替换身份必须逐镜头可追踪：`retention_analysis` 写 `<Picture 1> ([Shot 1]–[Shot N]): attribute_transfer - ...`，`detailed_description` 每个镜头都要写替换后人物的外观与动作。
- 动作描述按源视频节拍展开：起势、主动作、收势；写清身体朝向、重心、手脚轨迹、与镜头/环境的关系；不要只写“跳舞”“打斗”。
- 声音：沿用源音轨时 `overall_soundscape` 写 `<Audio 1>: fully_copy`（或 `partially_copy` 并说明改动）；观众专属配乐只写 `non_diegetic_music`。
- 对白按首次发声分配 `(S1)`、`(S2)`，跨镜头不换号；替换人物不自动获得原说话人声线，除非用户明确要求声音也替换。
- 多人替换必须写映射顺序（例：`<Picture 1>` → 画面左侧蓝衣人物），并在每个镜头保持左右关系一致。

## 5. 模板（单人替换，5 秒）

```text
subject_definitions:
<Picture 1>: reference identity for the replacement subject. Adult [gender/age], [face shape], [hair], [skin tone], [body type], wearing [outfit + accessories]. Used only for identity, hair and outfit; do not copy the picture background.
<Video 1>: source performance and camera reference. Provides body motion, timing, camera movement and scene layout. Its original performer's identity is explicitly excluded.
<Audio 1>: original production audio of <Video 1>, reused as the target video's audio track.

summary:
[video editing + reference generation + audio reuse] The target video is an edited version of <Video 1>, replacing its performer with the subject defined by <Picture 1> while preserving the choreography, camera motion and scene layout of <Video 1>.

retention_analysis:
<Video 1> (body motion, timing, camera movement, scene layout): fully_preserved - the target video follows the same action beats and camera path.
<Video 1> (original performer identity): weak_reference - identity is not retained.
<Picture 1> ([Shot 1]): attribute_transfer - face, hair and outfit are transferred to the performer in the target video.
<Audio 1>: fully_copy - reused 1:1 as the final audio track.

detailed_description:
[Shot 1] ... (按节拍逐段写：构图、人物、环境、动作、镜头、声音)

overall_soundscape:
...

non_diegetic_music:
N/A
```

## 6. 停止条件

- 源视频超过 15 s 且未确认分段策略：停止，先出分段方案。
- 替换人物图为多人/拼图/严重遮挡：停止，要求重提供。
- 用户要求“保留原人物脸但换身体/换服装”或“局部替换”而当前工作流只支持整体换人：停止，说明能力边界并给替代方案。
- 需要二采高分辨率但本机缺 `w4a8` + turbo LoRA + latent upscaler：停止在首采，标注缺模型，不得假称已配置。
- 源视频含多人物且未给映射：停止，先确认谁换谁。
