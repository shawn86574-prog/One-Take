# 光源设计｜Lighting Design

> 光源不是“打亮”，是权力、距离、温度和心理状态。
> 冷主题：压暗前景，主体给硬 key，冷色温，负 fill，留黑。
> 扩展库：18 种特色打光方案（含钠灯、霓虹、底光、顶光、负 fill、红外等）与 12 组镜头+打光配方，见 `references/ref/REF-17-avant-garde-camera-lighting.md`。

## 1. 先问五个问题

1. 这场戏的权力在谁身上？
2. 光从哪来，为什么在那里（窗、街灯、屏幕、火）？
3. 主体要和背景分开吗，靠 key 还是 rim？
4. 前景要压多黑，观众先看谁？
5. 色温是统一冷，还是冷底 + 一个暖点？

## 2. 冷峻/疏离配方

```text
key：硬光、侧后 45°、5600–6500K、窄束
fill：负 fill，光比 8:1 以上
rim：冷白或青，勾轮廓，不照脸
background：压暗，留负空间
foreground：旗板/黑布压暗，前景比主体低 2–3 档
practical：一个暖色实用光源（钠灯/钨丝）做冷暖对比
black level：低，但不死黑；肤色仍要可读
```

效果：人物被孤立，空间冷，前景有压迫感。

## 3. 组合 → 情绪

| 组合 | 情绪 | 用法 |
|---|---|---|
| `KEY_HARD_SIDE_5600K + FG_DARK + RIM_COOL` | 冷峻、疏离 | 冷主题对峙 |
| `KEY_HARD_BACK_6000K + COMP_SILHOUETTE` | 神秘、威胁 | 登场 |
| `KEY_SOFT_TOP_4300K + FG_DARK + PRACTICAL_WARM` | 孤独、怀旧 | 夜街独行 |
| `KEY_SIDE_3200K + FILL_LOW + FG_DARK` | 压抑、危险 | 室内逼问 |
| `KEY_HARD_UNDER_5000K + ANGLE_LOW` | 不安、怪诞 | 反常时刻 |
| `KEY_WINDOW_5600K + COMP_NEGATIVE_SPACE` | 冷静、距离 | 冷对话 |
| `KEY_RIM_ONLY + BLACK_BG` | 不可读、宿命 | 结尾 |

## 4. 每场光源方案字段

```text
lighting_id：
主题/情绪：
key：方向 / 高度 / 硬软 / 色温 / 光比
fill：有无 / 比例 / 色温
rim：有无 / 颜色 / 强度
background：亮度 / 颜色 / 负空间
foreground：压暗方式 / 目标档位
practical：光源 / 颜色 / 位置
atmosphere：烟/雾/雨/尘
肤色目标：
参考：
```

## 5. 连续性

- 同场景同一 `lighting_id`；时间/天气变化写偏移量和理由；
- 光源必须有画内动机，不能凭空打光；
- 冷暖对比只允许一个主暖点，不许满画面暖色；
- 前景压暗不能压到主体看不清。

## 6. P0

- 平光、无光比、无来源；
- 前景和主体一样亮，观众不知道看谁；
- 色温随机漂移；
- 冷主题却用满画面暖光；
- 光源方案没有参考/没有动机。
