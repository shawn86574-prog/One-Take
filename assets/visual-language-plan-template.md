# 视觉语言方案模板｜Visual Language Plan

> 规则见 `references/camera-language-atlas.md`、`references/lighting-design.md`。每场至少 3 种语言装置。

## 1. 场景

```text
scene_id：
时间/天气：
权力关系：
情绪曲线：
color_script：
```

## 2. 镜头表

| shot_id | 语言意图 | 标签 | 焦段 | 高度 | 角度 | 运动 | 构图/焦点 | 光源 | 含义 | 参考 |
|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | |

标签示例：`LENS_14MM + HEIGHT_GROUND + MOVE_TRACK_IN + COMP_FG_OCCLUSION`。

## 3. 光源方案

```text
lighting_id：
key：方向 / 高度 / 硬软 / 色温 / 光比
fill：
rim：
background：
foreground：
practical：
atmosphere：
肤色目标：
```

## 4. 大胆组合关键帧测试

| 组合 | 测试镜头 | 目的 | 通过标准 | 状态 |
|---|---|---|---|---|
| 14mm 贴地前移 | | 威胁/压迫 | 空间不变形到失真、主体可读 | pending |
| dutch 15° 手持 | | 失衡 | 轴线仍可读 | pending |
| dolly zoom | | 心理失重 | 背景压缩自然 | pending |
| split diopter | | 两空间同框 | 焦平面不穿帮 | pending |

## 5. 参考入库

| 来源 | 时间码 | 标签 | 语言含义 | 许可 | 是否已入库 |
|---|---|---|---|---|---|

## 6. 自检

- [ ] 每场 ≥3 种语言装置；
- [ ] 同一组合 ≤40%；
- [ ] 每个标签有动机；
- [ ] 冷主题有前景压暗 + 主体 key；
- [ ] 大胆组合先关键帧验证；
- [ ] 参考视频有来源/时间码/许可。
