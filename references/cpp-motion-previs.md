# C++ Motion Previs｜本地 C++ 运动预览接入

> 用途：在花钱生成 AI 视频之前，用本地 C++ 软件渲染器把**镜头运动、切点、景别、屏幕方向、主体尺度**跑成静音、480 宽 / 12fps 的参考 MP4。它只做“运动/时间/空间”预览，不做最终画面、角色表演和声音；只求看清运动，不追清晰度。
> 工具：`cth9191/cpp-motion-guide` @ `59217c6`，MIT；Linux 启动器 `linux_guide.py`，渲染走 `engine/cpu.cpp`（CPU 软件渲染）；Mac 用 Metal、Windows 用 D3D11 官方启动器。
> 本机路径：`<cpp-motion-guide 安装目录>/`（以实际安装位置为准，不写进项目交付物）。
> 配套：`references/transition-and-camera-prompts.md`（运镜语义）、`references/clip-continuity-and-generation.md`（尾态/重叠）、`references/editing-grammar.md`（切点/EDL）、`assets/shot-brief-template.md`（镜头合同）。

## 1. 它是什么 / 不是什么

| 是 | 不是 |
|---|---|
| 本地 CPU 光线投射/软件渲染，无 GPU、无云、无 API Key | 不是最终成片渲染器 |
| 静音 480×270（横）/ 270×480（竖）、默认 12fps 的灰模运动预览 | 不是角色动画/绑定/面部表演工具 |
| 用 C++ 写相机、焦距、镜头运动和简单几何体 | 不是 Blender/Unreal 的替代品 |
| 精确到帧的切点、镜头长度、片长、屏幕方向 | 不提供材质、灯光、毛发、布料、流体 |
| 输出 MP4 + JSON（引擎/影片源码哈希、编译、耗时） | 不生成声音、对白、BGM |
| 适合在 AI 生成前验证“怎么拍、怎么剪” | 不适合当 Look 参考或成片镜头 |

**结论**：它是**预演（previs）**，不是成片。灰模只提供运动与时间，最终画面仍由资产、关键帧和视频模型决定。

**规格原则**：P1 只要看清“怎么动、在哪切、往哪走”，480 宽 / 12fps 已足够；1080p / 24fps 只浪费渲染时间，不提高判断价值。时间轴仍按成片帧率换算：12fps 下 1 帧 = 1/12 秒，记录切点用秒或成片帧号，不用 previs 帧号直接当 EDL 帧号。

## 2. 在工作流中的位置

**白模提供环节必问（P0-R，v2.24.0）**：项目启动时必须向 USER 确认「白模在哪个环节提供」，三选一：① Agent 用本工具的 C++ previs 生成白模预演；② 用户提供白模文件；③ 本次不需要白模。答案记入 `00_项目启动确认.md` 与台账 P1。**不问此题不得进 B1 分镜**。规则见 `references/story-direction-protocol.md` §5。RV2V/换人流程例外（见 §2.2），但仍需在启动确认表中记录「不适用」及理由。

**白模与资产/道具的先后关系**：P1 白模在 **A1 资产圣经（G1 人物 / G2 服装道具 / G3 场景）之前**。道具在 B1 分镜时已逐镜登记（谁拿什么、在哪），但只作清单字段；白模里道具用粗几何占位，仅验证走位、切点、空间关系与轴线（灰模标记物在提示词阶段必须替换为真实道具）。运动定死后，正式的人物/道具/场景资产设计才在 A1 锁定，避免资产精做后走位不成立而返工。用户提供的外部白模若自带道具几何，登记为 P1 证据后同样只作运动参考，正式道具资产仍在 A1 锁定。

```text
剧本锁定 S2
  → 分镜 / 镜头清单 B1
  → C++ Motion Previs P1（可选，复杂运动/多镜切点必做）
  → 资产圣经 A1 / 关键帧 K1
  → H3 / 视频模型 C1
  → 剪辑 E1 / QC Q1
```

### 2.1 什么时候必做

- 复杂运镜：螺旋俯冲、FPV 穿越、360° roll、希区柯克变焦、长镜头环绕、一镜到底；
- 多镜切点：需要在生成前确认总帧数、每镜长度、动作峰值和转场帧位；
- 空间/轴线：多人走位、追逐、打斗、门内外、上下楼，必须验证屏幕方向和主体尺度；
- 高风险镜头：AI 模型经常搞错空间关系、左右方向、镜头速度的镜头；
- 预算控制：一条镜头要反复抽卡，先用 previs 把运动定死，再生成。

### 2.2 什么时候不做

- 对话/微表情/表演特写：灰模没有脸和表演，预演价值低；
- 简单静态镜头、空镜、产品特写：直接写提示词更快；
- 依赖布料、流体、毛发、破碎、烟雾形态的镜头：C++ 引擎不模拟这些；
- 最终 Look 确认：灰模颜色/材质不代表成片，不能当调色或资产参考；
- 需要精确口型/歌声对齐的镜头：previs 无音频，口型仍按配音实测；
- **参考视频换人 / 动作替换（RV2V、Recast、动作迁移、舞蹈替换）**：源视频本身已给出真实运动、时间、机位和切点，再渲灰模是重复劳动。直接走 `references/ref/REF-18-action-character-replacement.md` 与 `references/minimax-h3/character-replacement-rv2v.md`，P1 记 `skipped` + `skip_reason: source_video_provides_motion`。

不做时在 stage ledger 的 P1 写 `skipped` + `skip_reason`，不能默认省略。

## 3. 接入步骤

### 3.1 先锁镜头清单

从 `assets/shot-list-template.md` / `assets/shot-brief-template.md` 提取每个镜头：

| 字段 | 用途 |
|---|---|
| `shot_id` | 与分镜/EDL/H3 一致 |
| `frames` / `fps` | 精确到帧的镜头长度 |
| `camera_start` / `camera_end` | 起幅/落幅机位（世界坐标） |
| `target_start` / `target_end` | 起幅/落幅看向点 |
| `lens_mm` | 焦距（36mm 画幅） |
| `movement` | 推/拉/摇/移/跟/环绕/升降/滚转/变焦 |
| `subject_size_m` | 主体近似尺寸，用于尺度校验 |
| `screen_direction` | 左→右 / 右→左 / 朝向/背向 |
| `action_beats` | 动作峰值帧、转场峰值帧 |
| `known_limitations` | 灰模无法表达的部分 |

### 3.2 新建影片

```bash
cd /path/to/cpp-motion-guide
python3 linux_guide.py --check          # 检查 g++ / ffmpeg / libx264
python3 linux_guide.py --list           # 列出 alpine / starter
python3 linux_guide.py --new my-film    # 以 starter 为模板新建
```

### 3.3 写 `films/my-film/film.cpp`

只写相机、镜头、简单几何体和动作，不写材质/灯光/角色细节。最小结构：

```cpp
#include "film.hpp"

void stage(Scene& s, Beat& t) {
    // t.seconds = 全片时间；t.u = 当前镜头 0..1；t.shot = 镜头序号
    if (t.shot == 0) s.camera({-2.8 + 2*t.u, 1.2, 7}, {-2.25, 1, 0}, 34);
    else             s.camera({t.u*4 - 2, 1.0, 3}, {0, 1, 0}, 41);

    s.group = GROUND;
    s.box({}, {0, -0.1, 0}, {80, 0.2, 50}, 0xb6b3a1);
    s.group = SET;
    for (int i = -12; i <= 12; i++)
        s.box({}, {i*1.0, 1.5, -3}, {0.35, 3, 0.3}, 0x557282);
    if (s.empty) return; // clean pass 不画动态主体
    s.group = LEAD;
    s.ball({}, {t.u*4-2, 0.48, 0}, {0.48, 0.48, 0.48}, 0xe75a27, 0, 16);
}

const Film film{12, {{"Wide", 24, stage}, {"Track", 24, stage}}};
```

**映射规则**：

| 分镜字段 | film.cpp 写法 |
|---|---|
| 机位起/止 | `s.camera(position, target, lens_mm)` 内用 `t.u` 插值 |
| 焦距 | 第三个参数，36mm 画幅；24–35 广角，50 标准，85 长焦 |
| 推拉 | 相机位置沿视线轴线性/缓动变化 |
| 摇移 | target 或相机位置横向/纵向变化 |
| 环绕 | 相机位置绕主体做 sin/cos 圆弧，target 锁主体 |
| 升降 | 相机 y 变化，target 保持 |
| 滚转 | `s.roll`（弧度），注意地平线 |
| 变焦 | 焦距随时间变化，机位同步反向移动做 Dolly Zoom |
| 主体尺度 | `ball/box` 的尺寸用米，放一个 1.7m 人体参照物 |
| 切点 | `Film{24, {{"ShotA", framesA, stage}, {"ShotB", framesB, stage}}}` |
| 屏幕方向 | 世界坐标 X/Z + 相机侧别固定，不要靠后期镜像 |

### 3.3.1 规格：480 宽 / 12fps（P0）

上游默认 1920×1080 / 24fps。P1 只判断运动，不需要该规格，本地改四处后重编：

| 文件 | 改什么 |
|---|---|
| `engine/cpu.cpp` | `constexpr int width = 480, height = 270;`（竖屏写 `270, 480`） |
| `engine/film.hpp` | 视锥常量 `s.lens*1920/36.` → `s.lens*480/36.`；`{s.low,1920},{s.high,1080}` → `{s.low,480},{s.high,270}` |
| `guide.py` | `-video_size 1920x1080` → `480x270`；ffprobe 断言里的 `1920,1080` → `480,270` |
| `films/<name>/film.cpp` | `const Film film{12, ...}` |

只改本地副本，不改上游语义；工具升级后重打补丁。镜头长度按 12fps 计帧：2 秒 = 24 帧，5 秒 = 60 帧。

实测（Linux CPU 4 workers）：`starter` 48 帧 480×270/12fps 导出 **0.304s**；改造前 96 帧 1920×1080/24fps 为 2.990s，约 10 倍差距。

不想改源码时，可保留默认渲染再降规（耗时不变，只减小文件，不推荐）：

```bash
ffmpeg -y -i renders/my-film/my-film-guide.mp4 -vf "fps=12,scale=480:-2" -an \
  -c:v libx264 -crf 20 previs/my-film/my-film-guide-480p12.mp4
```

### 3.4 跑检查 / 单镜 / 全片

```bash
python3 linux_guide.py my-film --info             # 帧率、镜头、总帧数
python3 linux_guide.py my-film --shot 2           # 只渲第 2 镜（1-based）
python3 linux_guide.py my-film --start 45 --frames 5  # 渲 45 帧片段
python3 linux_guide.py my-film                    # 全片 guide pass
python3 linux_guide.py my-film --pass wire        # 线框
python3 linux_guide.py my-film --pass clean       # 干净场景
python3 linux_guide.py my-film --pass depth       # 深度
python3 linux_guide.py my-film --pass ids         # 主体 ID/剪影
```

输出：`renders/my-film/my-film-guide.mp4` + 同名 `.json`。JSON 记录 `renderer_sha256`、`film_exe_sha256`、`engine_source`、`film_source`、编译器、`export_seconds`、`film_frames` 与 `shots[]`；**这个 JSON 是 previs_rev 的证据**，不要只交 MP4。

### 3.5 看五遍 pass

| pass | 看什么 | 通过条件 |
|---|---|---|
| `guide` | 运动、切点、节奏 | 每镜长度正确，切点落在动作/转场峰值 |
| `wire` | 空间、遮挡、穿模 | 相机不穿墙/不穿人，遮挡关系成立 |
| `clean` | 场景/尺度/参照物 | 主体与门/桌/台阶的比例可信 |
| `depth` | 前后景分离 | 主体与背景/前景层次清楚，无粘连 |
| `ids` | 主体数量/剪影 | 主体数正确，剪影可辨，无多余分身 |

### 3.6 锁定 `previs_rev`

- 首次通过五遍 pass 记 `previs_rev = 1`；镜头运动/切点/焦距变更才递增，重渲同一版本不升版。
- 在 `production/stage_ledger.json` 的 P1 阶段填 `approved_by`、`approved_at`、`artifacts`、`skip_reason`（若跳过）。
- 交付物：`previs/<film>/<film>-guide.mp4`、`<film>-guide.json`、`films/<film>/film.cpp`、`previs-notes.md`（已知限制）。

## 4. 与 H3 / Ref2VA 的引用方式

previs MP4 只作为**运动/时间参考**，不是 Look 参考。推荐写法：

```text
@video1 提供镜头切分、景别、机位移动、主体距离和动作节拍；只参考运动与时间，
不要把灰模的颜色、材质、几何形状当成最终画面。
@image1–@imageN 决定人物身份、服装、场景材质与光线。
保持 @video1 的镜头顺序、屏幕方向、主体数量和动作峰值；
允许自然的新动作与表演细节，但不得改变切镜点和总时长。
```

规则：

- 一个 previs MP4 对应一个镜头组/段落；不要拿全片预演当单镜参考。
- H3 的 `<Video N>` 只写运动参考；Look 仍由关键帧/资产参考决定。
- 灰模里的小球/方块只是位置标记；提示词必须用真实角色/道具替换，不能写“橙色球”。
- 屏幕方向、主体数量、切点、动作峰值是硬约束；材质、颜色、表情、光影是软约束。
- 若 previs 与最终资产比例不一致，以资产圣经为准，重渲 previs，不要改资产去迁就灰模。
- 转场帧位用秒或成片帧号记录后写入 EDL 的 `transition_duration_frames`；12fps 的 previs 帧号不能直接当 24fps EDL 帧号。
- **RV2V / Recast / 动作迁移不产生 previs**：这类任务的运动来源是源视频，不是灰模，不要给 `<Video N>` 同时塞源视频和 previs。

## 5. 与现有字段的映射

| 现有产物 | previs 对应 |
|---|---|
| `shot_id` | `Film.shots[].name` |
| `frames` / `fps` | `Shot.length` / `Film.fps` |
| `camera_id` / `axis_id` | 相机世界坐标与侧别 |
| `lens_mm` | `s.camera(..., lens)` |
| `movement` | `t.u` / `t.seconds` 驱动的相机函数 |
| `screen_direction` | 世界坐标 + 相机侧别，不靠镜像 |
| `action_beats` | `t.seconds` 阈值或 `t.u` 分段 |
| `transition_duration_frames` | 镜头长度/切点帧号 |
| `previs_rev` | P1 阶段版本号 |
| `previs_json` | 渲染证据（哈希/编译器/耗时） |

## 6. QC 清单

- [ ] `--check` 通过：g++、ffmpeg、libx264 可用；
- [ ] 输出规格为 480 宽 / 12fps（或已按 §3.3.1 降规并记录命令），没有渲 1080p；
- [ ] `--info` 的 fps、镜头数、总帧数与分镜表一致；
- [ ] 每个镜头长度精确到帧，切点帧号与 EDL 一致；
- [ ] 相机不垂直向上/向下看，焦距/太阳/远雾有效，三角形数 < 400 万；
- [ ] `guide` 看运动，`wire` 看穿模，`clean` 看尺度，`depth` 看分离，`ids` 看主体数；
- [ ] 屏幕方向、主体数量、动作峰值、切点四处无漂移；
- [ ] 灰模无法表达的部分已写入 `known_limitations`；
- [ ] MP4 + JSON 同时交付，JSON 含引擎/影片哈希、编译器、耗时；
- [ ] previs 未被当成 Look 参考上传给视频模型；
- [ ] 若跳过 P1，stage ledger 有 `skipped` + `skip_reason` + 用户确认；RV2V/Recast 的跳过理由写 `source_video_provides_motion`。

## 7. 失败与替代

| 现象 | 处理 |
|---|---|
| `g++` / `ffmpeg` 缺失 | 安装 g++ ≥ 13、ffmpeg（含 libx264），再跑 `--check` |
| 编译报 Windows DLL 声明 | Linux 用 `-D__declspec(x)=` 兼容；不要改引擎源码 |
| 三角形过多 | 简化场景，只保留运动判断需要的几何体；< 400 万 |
| 相机无效/看天看地 | 调整 `look` 与 `cam`，避免正上/正下；确保 lens/sun/farFog 有效 |
| 需要角色表演/布料/流体 | 不用本工具；改用 Blender/Unreal 或直接进视频模型 |
| 需要最终材质/灯光 | 不用本工具；灰模不是 Look |
| Mac/Windows | 用仓库官方 Metal/D3D11 启动器；Linux 用 `linux_guide.py` |
| 输出仍是 1920×1080 / 24fps | 按 §3.3.1 改本地三处源码与 `Film{12,...}` 重编；或退而用 ffmpeg 降规，但渲染时间不降 |

## 8. 交付合同

```yaml
previs:
  revision: 1
  renderer: cpp-motion-guide@59217c6
  backend: cpu            # linux cpu / mac metal / windows d3d11
  fps: 12
  resolution: 480x270      # 竖屏写 270x480
  total_frames: 48
  shots:
    - {name: Wide, frames: 24}
    - {name: Track, frames: 24}
  passes_checked: [guide, wire, clean, depth, ids]
  artifacts:
    mp4: previs/my-film/my-film-guide.mp4
    json: previs/my-film/my-film-guide.json
    source: films/my-film/film.cpp
  engine_source: <from json>
  film_source: <from json>
  renderer_sha256: <from json>
  film_exe_sha256: <from json>
  export_seconds: <from json>
  known_limitations:
    - 无角色绑定/面部表演
    - 无布料/流体/毛发
    - 灰模颜色不代表最终 Look
  replay_command: python3 linux_guide.py my-film
```

## 9. 命令速查

```bash
python3 linux_guide.py --check
python3 linux_guide.py --list
python3 linux_guide.py --new my-film
python3 linux_guide.py my-film --info
python3 linux_guide.py my-film --shot 2
python3 linux_guide.py my-film --start 45 --frames 5
python3 linux_guide.py my-film
python3 linux_guide.py my-film --pass wire
python3 linux_guide.py my-film --pass clean
python3 linux_guide.py my-film --pass depth
python3 linux_guide.py my-film --pass ids
# 不改源码时的降规参考（480 宽 / 12fps）
ffmpeg -y -i renders/my-film/my-film-guide.mp4 -vf "fps=12,scale=480:-2" -an \
  -c:v libx264 -crf 20 previs/my-film/my-film-guide-480p12.mp4
```

**注意**：本工具是本地预演，不替代 H3/视频模型，不替代最终剪辑，也不把灰模当资产或 Look 参考。
