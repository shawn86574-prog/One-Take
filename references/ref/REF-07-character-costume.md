# REF-07｜人物 / 服装资产

> `ref_bundle: REF-07`　`baseline_bundle: B1 character-design-continuity + B4 world-asset-identity-lock`　`workflow: 角色资产_Qwen21_三图参考`

## 1. 必读顺序

1. `REF-00-common.md`。
2. `references/character-sheet-and-personality.md`（四宫格、P3 无脸、性格底色、G1/G2）。
3. `references/asset-direction.md` §2（人物/服装资产圣经）。
4. `references/consistency-system.md` §2.2、§2.2.1、§4–§6（服装色卡、长片服装状态/战损、量化容差、后期校准）。
5. `references/production-skill-baselines.md` §2（B1/B4 打底）。

## 2. 最小输入包

- 上游 `Research Dossier`（`research/dossier.md`）与人物形象/性格/价值观/服装的资料依据编号；未交不得开始设计。
- 角色设定与性格底色、年龄/体型、服装结构、身份锚来源、参考图授权状态、项目色温基准。

## 3. 输出合同

- 干净身份图：一张正脸、清晰五官、无遮挡；
- 四宫格 2×2：P1 `FACE FRONT`、P2 `FACE SIDE`、P3 `BODY FRONT (NO FACE)`、P4 `BACK`；
- P3 顶边切在下巴下方、头出画，只保留颈/肩/躯干/腿/鞋，不画五官和面部配饰；
- 下排从头到鞋完整全身，P3 不是身份锚；
- 性格底色转译：体形/体态 → 服装轮廓/材质 → 配饰/DNA 物件 → 妆发 → 常态神态 → 步态/手部习惯，至少 3 项可见依据；
- 记录 `identity_anchor_source`、`personality_baseline`、`personality_visible_evidence`；
- 每镜 `consistency-contract.json`：人物/服装 `id@version`、HEX、材质、版型、`state`、`damage_map`、`transition_from`、参考哈希；`status=locked` 才能提交 H3；
- 长片/跨幕：每个阶段至少一套服装（通常 2 套以上），并交服装状态矩阵；同一连续战斗用一套服装 + 多状态，不新建款式。

## 4. P0 / 验收门

- 没有服装圣经/色卡；用“同款/深色系/古装”代替款式与 HEX；只靠文字锁服装、不带参考图；
- 长片人物只有一套服装、每场换一套新衣，或战损/血污/湿痕下一镜自愈；
- P1/P2 不是同一张脸；P3 有脸或头未出画；
- 下排缺腿/缺鞋；四宫格被当成“四格都无脸”；
- 性格底色少于 3 项可见依据；
- 未用 Qwen21 流程、参考图来源不明。

## 5. 禁止

- 把 P3 当身份锚去锁脸；
- 用同一张图同时承担身份、服装、全身三种职责；
- 擅自把第三方模板整套复制进资产。

## 6. 群像区分抓手（P0）

同场 ≥3 人时，每人至少写 3 项可画面区分项，禁止只靠换脸：

- 身高/体格：具体 cm、肩宽差、体型；
- 轮廓：发型剪影、肩线、站姿、服装外轮廓；
- 配色：主色 HEX 与面积比，不写“深色系”；
- 标志物：武器、配饰、疤、纹样、携带方式；
- 步态/手部习惯/常用姿态；
- 声音身份：音色、语速、口音。

输出 `ensemble_distinction` 表；两人以上有两项重合时，必须改资产或改调度，不得靠镜头虚化蒙混。

## 7. 战斗身份字段（P0）

每个参战角色除身份/服装外必须写：

| 字段 | 内容 |
|---|---|
| `weapon` | 武器/拳种/法器，数量与尺寸 |
| `grip` | 持握手、握法、换手规则 |
| `stance` | 起手架势、重心脚、护架高度 |
| `power_side` | 发力侧/惯用手/发力链 |
| `range` | 有效攻击距离与步法 |
| `weakness` | 弱点/破绽/代价 |
| `signature` | 1 个可复用的标志动作 |
| `damage_state` | 战损/武器损耗状态 |

缺 `weapon / grip / power_side / weakness` 任一项，不得进打戏分镜；跨镜必须保持惯用手、武器数量和握法，换手需可见动作交代。
