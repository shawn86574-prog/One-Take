# REF-05｜分镜 / 动作

> `ref_bundle: REF-05`　`baseline_bundle: B1 storyboard-previsualization + B4 storyboard-shot-design + action-choreography-camera-logic + continuity-editing-axis-match`

## 1. 必读顺序

1. `REF-00-common.md`。
2. `references/shot-dramaturgy.md` §1–§5（镜头 8 问、调度、预告片密度）。
3. `references/minimax-h3/action-scene-direction.md` §3、§7（动作节拍、武器锁、示例非模板）。
3. `assets/h3-templates/action-block-library.md`（A01–A07，含 A07 武器锁后门）。
4. `references/multicamera-language.md`（动作多机位与轴线）。
5. `references/production-skill-baselines.md` §2（B1/B4 打底）。
6. `assets/shot-brief-template.md`（每镜 8 问与调度模板）。
7. `references/spatial-inheritance-proof.md`（跨镜空间继承证明）。
8. `references/composition-language.md`（构图意图、工具与景别/焦段选择）。
9. `references/camera-language-atlas.md`（动作镜头的高度/角度/运动、组合→含义、大胆组合关键帧验证）。

## 2. 最小输入包

- 动作节拍表、角色/武器资产、场景空间与轴线、可用 Clip 时长、上一 Clip 实际出口。

## 3. 输出合同

- 动作节拍表：起势→路径→接触→可见结果→结束状态；
- 逐镜分镜：景别、机位、轴线、动作方向、道具状态、镜头语言标签与动机；
- 每个可见眼睛的角色写 `gaze_target` 与屏幕方向；打戏也要写对手/武器/落点的视线，不能只写动作；
- `visual_language_plan` 中的大胆组合（14mm 贴地、dutch、whip pan 等）已列关键帧测试，不在未验证时直接进 H3；
- 武器连续性：实体武器数量/手/握法/刀身方向；需要时声明 `vfx_weapon_manifestation`；
- 抽帧/变速只在极端加速、风格化爆发或生成速度不达标时使用，并写明目标时长。

## 4. P0 / 验收门

- 8 问缺项，或镜头可被静帧替代；
- 分镜只写动作不写视线落点，导致角色看镜头或视线无落点；
- 把快节奏武打示例当模板，只换名字/武器；
- 每个动作镜头都抽帧/变速；
- 武器锁后门未声明，或特效武器做成实体复制刀；
- 动作方向与轴线冲突、上一 Clip 出口不接。

## 5. 禁止

- 用快切掩盖动作不成立；
- 为“更燃”堆不可执行的动作量；
- 让同一招在不同 Clip 重复冒充新回合。
