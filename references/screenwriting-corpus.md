# Screenwriting Corpus｜剧本与方法书本地知识库

> 用途：给 REF-02 编剧/节拍 Agent 一个可检索、可追溯的本地剧本库入口。只借结构与节拍，不复制台词、人物和具体桥段。
> 配套：索引模板 `assets/corpus-index-template.csv`；体检规则 `references/script-doctor.md`。

## 1. 边界（P0）

- 入库对象是**结构样本**，不是“可改写素材”。允许提取：幕/场功能、节拍顺序、冲突升级方式、信息释放节奏、类型承诺、场景长度分布、对白/动作比例。
- 禁止：逐句改写；连续 8 个词以上与原作重合；替换角色名后复用桥段；复制独特设定、专有名词、标志性台词或镜头设计。
- 许可分级：`PUBLIC_DOMAIN`（公版）、`USER_OWNED`（用户自有）、`LICENSED`（已授权）可存全文；`INDEX_ONLY` 只存元数据与链接，不落全文；`DO_NOT_USE` 不入库。
- 每份文件必须有来源、获取日期、许可、`sha256`。无来源的“网上剧本”按 `INDEX_ONLY` 处理，不得作为改写底本。

## 2. 索引字段

| 字段 | 说明 |
|---|---|
| `corpus_id` | 唯一 ID，如 `CRPS-001` |
| `title` / `author_or_source` / `year` | 作品与来源 |
| `language` / `format` | 语言；`screenplay` / `novel` / `method_book` / `beat_sheet` |
| `genre` / `structure_tags` | 题材；如 `three_act`、`save_the_cat`、`kishotenketsu`、`short_drama_hook` |
| `beat_model` | 实际节拍模型或自建节拍序列 |
| `scene_count` / `dialogue_ratio` | 场次数；对白页占比 |
| `problem_tags` | 该样本可回答的结构问题，如 `weak_opening`、`sagging_midpoint`、`villain_motive` |
| `license` / `file_path` / `sha256` | 许可、路径、哈希 |
| `allowed_use` | `STRUCTURE_ONLY` / `METHOD_ONLY` / `QUOTE_LIMITED` |
| `notes` | 可借点与明确不借点 |

## 3. 检索顺序

1. 先按 `genre`、`structure_tags` 过滤题材与结构类型；
2. 再按当前结构问题选 `problem_tags`（开场钩子弱、中段塌陷、反派动机薄、高潮无代价、场次功能重复）；
3. 只读命中条目的 `beat_model` 与 2–3 个对应场次，不整本通读；
4. 输出“借了什么结构、落在本项目哪一场、如何不同”，写入 REF-02 的 `corpus_usage`。

## 4. 借结构记录

```yaml
corpus_usage:
  - corpus_id: CRPS-001
    borrowed_structure: "三幕二转折；第二幕中点由盟友背叛触发"
    target_scene: "S07-S09"
    difference: "背叛者改为主角主动试探后暴露，保留因果但换掉场面"
    license_check: "PUBLIC_DOMAIN / sha256 已登记"
    word_overlap_check: "无连续 8 词重合"
```

## 5. 质量门

- 没有索引、哈希、许可就读全文改写：`P0`；
- 借用后与原文连续 8 词重合：必须重写，不得用同义词替换蒙混；
- 只借“氛围/感觉”而不落结构：视为无效引用；
- 直接用真实影视剧台词、人物名或标志性桥段：禁止；
- 把方法书当固定模板套所有项目：按本项目时长、平台与类型重算。

## 6. 与流程的接线

- REF-02 开工先读本文件与 `assets/corpus-index-template.csv`，再读 `REF-00-common.md`；
- 结构选择写入 §4.1–4.2 的创意内核与节拍表，标明 `corpus_id` 与差异；
- 剧本锁定前由 `references/script-doctor.md` 体检，体检报告与 `text_rev` 一并存档；
- 用户自有剧本默认 `USER_OWNED`，未经许可不得外传或写入公共案例。
