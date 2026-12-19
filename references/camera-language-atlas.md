# 镜头语言图谱｜Camera Language Atlas

> 目的：打破“慢推 + 过肩反打 + 焦点由远到近”的单一语法。
> 用法：每个镜头先选**语言意图**，再选镜头/机位/运动标签；标签必须能解释“为什么是这个镜头”。
> 扩展库：18 种先锋镜头语言 + 18 种特色打光 + 12 组组合配方，见 `references/ref/REF-17-avant-garde-camera-lighting.md`；本文件负责标签词表与基础规则，REF-17 负责“前卫用法与来源”。

## 1. 标签词表

### 1.1 焦段
`LENS_14MM` 超广角，空间拉伸、压迫、不安
`LENS_18MM` 广角，环境吞人
`LENS_24MM` 广角纪实，近身
`LENS_35MM` 人文双人
`LENS_50MM` 中性接近人眼
`LENS_85MM` 压缩、隔离、亲密
`LENS_135MM` 强压缩、窥视、命运感

### 1.2 机位高度
`HEIGHT_GROUND` 贴地，威胁/英雄化
`HEIGHT_LOW` 低机位，权力
`HEIGHT_EYE` 平视，中立
`HEIGHT_HIGH` 高机位，弱势
`HEIGHT_OVERHEAD` 俯拍，命运/控制

### 1.3 角度
`ANGLE_FRONT` 正面
`ANGLE_3Q` 三四侧
`ANGLE_PROFILE` 侧脸
`ANGLE_BACK` 背身
`ANGLE_DUTCH_8` 8° 倾斜，失衡
`ANGLE_DUTCH_15` 15° 倾斜，危险

### 1.4 运动
`MOVE_STATIC` 固定
`MOVE_PUSH_SLOW` 慢推
`MOVE_PULL` 后拉
`MOVE_TRACK_IN` 前移
`MOVE_TRACK_LAT` 横移
`MOVE_ORBIT` 环绕
`MOVE_CRANE_UP` 升
`MOVE_CRANE_DOWN` 降
`MOVE_WHIP_PAN` 甩
`MOVE_HANDHELD` 手持
`MOVE_SNAP_ZOOM` 急推
`MOVE_DOLLY_ZOOM` 变焦推拉
`MOVE_TILT` 俯仰
`MOVE_PEDESTAL` 升降

### 1.5 构图/焦点
`COMP_FG_OCCLUSION` 前景遮挡
`COMP_NEGATIVE_SPACE` 负空间
`COMP_FRAME_IN_FRAME` 框中框
`COMP_REFLECTION` 反射
`COMP_SILHOUETTE` 剪影
`COMP_ONE_POINT` 单点透视
`COMP_SYMMETRY` 对称
`COMP_SPLIT_DIOPTER` 分裂屈光
`FOCUS_RACK_FAR_TO_NEAR` 焦点远到近
`FOCUS_RACK_NEAR_TO_FAR` 焦点近到远
`FOCUS_DEEP` 深焦

## 2. 组合 → 含义

| 组合 | 含义 | 适用 |
|---|---|---|
| `LENS_14MM + HEIGHT_GROUND + MOVE_TRACK_IN` | 威胁逼近、空间被压缩 | 反派压场、战斗起手 |
| `LENS_14MM + ANGLE_DUTCH_15 + MOVE_HANDHELD` | 失衡、危险、失控 | 突袭、混乱 |
| `LENS_24MM + COMP_FG_OCCLUSION + MOVE_TRACK_LAT` | 旁观、被遮挡的秘密 | 权力观察、偷听 |
| `LENS_35MM + HEIGHT_EYE + MOVE_STATIC` | 克制、对峙 | 冷面对话 |
| `LENS_50MM + COMP_NEGATIVE_SPACE + MOVE_STATIC` | 孤立、疏离 | 冷主题人物 |
| `LENS_85MM + ANGLE_3Q + FOCUS_RACK_FAR_TO_NEAR` | 心理转向、注意转移 | 反应镜头 |
| `LENS_135MM + COMP_FRAME_IN_FRAME + MOVE_PUSH_SLOW` | 窥视、命运压迫 | 结尾、宿命 |
| `HEIGHT_OVERHEAD + COMP_SYMMETRY + MOVE_STATIC` | 宿命、被安排 | 开场/终局 |
| `COMP_SILHOUETTE + LIGHT_RIM + MOVE_STATIC` | 神秘、不可读 | 登场 |
| `COMP_REFLECTION + LENS_50MM + FOCUS_RACK_NEAR_TO_FAR` | 自我欺骗、双重性 | 反转 |
| `MOVE_WHIP_PAN + LENS_24MM` | 突发、追视 | 打斗转场 |
| `MOVE_DOLLY_ZOOM + LENS_35MM` | 世界崩塌、心理失重 | 震惊时刻 |
| `MOVE_SNAP_ZOOM + LENS_85MM` | 直觉、危险聚焦 | 发现 |
| `COMP_SPLIT_DIOPTER + LENS_50MM` | 两个空间同时在场 | 对峙 |
| `MOVE_ORBIT + LENS_35MM + HEIGHT_LOW` | 包围、权力旋转 | 高潮 |

## 3. 场景级规则

- 每个场景至少 3 种不同语言装置，不允许全场景同一组合；
- 同一组合不得超过该场景镜头数的 40%；
- 大胆组合先在**关键帧**试，成本低；关键帧通过再进 H3；
- 每个标签必须写动机：信息、权力、情绪、空间四问至少答一个；
- 不允许“慢推”作为默认；慢推必须有明确心理动机。

## 4. 视频参考入库

用户给参考视频时：

1. 抽镜头边界与关键帧；
2. 估计焦段、机位高度、角度、运动、构图、光源；
3. 打标签，写 `source / timecode / 语言含义`；
4. 只借语言，不复制受保护画面；
5. 写入 `references/camera-language-atlas.md` 的“参考入库”表或项目 `visual/reference_ingest_log.csv`。

## 5. P0

- 全片只有慢推/过肩/焦点远到近；
- 标签没有动机；
- 大胆组合未在关键帧验证就直接烧 H3；
- 参考视频未记录来源/时间码/语言含义；
- 用“电影感/高级感”代替镜头语言。
