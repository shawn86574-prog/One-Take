# REF-17 先锋镜头语言与特色打光打底库

- 归属岗位：REF-16 视觉语言设计师（主读）、REF-04 摄影/灯光、REF-05 分镜/动作
- 版本：1.0（2026-12-10）
- 性质：网络调研后的**词汇库 + 用法库**，不是“炫技清单”，也不是对任何一部影片的复制。
- 使用顺序：先写镜头意图（信息/权力/情绪/空间）→ 选 1 个主装置 → 选 1 个打光方案 → 再选焦段/机位/运动 → 最后写标签。
- 硬规则：每场至少 3 种语言装置；同一组合不超过 40%；未在关键帧验证的大胆组合，不得直接进 H3。
- 来源等级：以下多为电影节/器材厂商/电影教学网站的二级资料，用于建立词汇和用法；涉及具体影片的“事实性”判断，仍需回到原片抽帧确认。

---

## 0. 怎么用这个库

1. **不要从技术名开始，从意图开始。** 例如先写“这场要让观众感到剑心被比古的高度压住”，再选 `HEIGHT_GROUND + LENS_14MM + COMP_FG_OCCLUSION`，而不是先决定“我要 14mm”。
2. **一个镜头只允许一个主装置。** 第二个装置只能是辅助（例如 dutch 8° 辅助低机位），不能同时 dolly zoom + snorricam + shutter drag。
3. **先关键帧，后 H3。** 所有带“风险：高”的条目，必须先出 1–3 张关键帧，确认脸、手、武器、空间没有崩，再写视频提示词。
4. **每条都要能回答“为什么”。** 答不出“这个倾斜/这个色温/这个镜头运动改变了什么信息或权力关系”，就删掉。
5. **入库要带证据。** 用户给参考视频时，记录 `source_url / 时间码 / 镜头ID / 标签 / 含意 / 许可`；只保存截图不算入库。

---

## A. 镜头语言 18 种

### C01 Dolly Zoom｜`MOVE_DOLLY_ZOOM`
- **含意**：主体在画面里大小不变，背景透视却被拉扯；世界在角色认知崩塌的瞬间变形。
- **用法**：顿悟、恐惧、失重、创伤回闪。前景必须有稳定主体，背景必须有强纵深（走廊、门框、长街、树林）。
- **组合/参数**：`MOVE_DOLLY_ZOOM + FOCUS_DEEP + LENS_35MM/50MM`；推轨与变焦反向、同速。
- **风险**：背景没有纵深就看不出来；速度不匀会像廉价变焦；不要叠 handheld。
- **来源**：[Adobe: dolly zoom](https://www.adobe.com/uk/creativecloud/video/production/cinematography/camera-shots-and-angles/dolly-zoom-shot.html)、[In Depth Cine: 5 unusual shots](https://www.indepthcine.com/videos/5-unusual-shots)

### C02 Split Diopter｜`COMP_SPLIT_DIOPTER`
- **含意**：两个不同距离的信息同时清晰，制造“命运同框 / 被监视 / 权力并置”，观众无法用剪接逃避。
- **用法**：前景人物 + 背景人物/屏幕/证据；De Palma 式窥视；对话中让观众同时看见说者和听者。
- **组合/参数**：`COMP_SPLIT_DIOPTER + FOCUS_DEEP`；分割线压在暗部、纯色墙、门框，避开脸。
- **风险**：分割线穿脸、bokeh 断层；移动镜头更难藏；广角大光圈更明显。
- **来源**：[MasterClass: split diopter](https://www.masterclass.com/articles/split-diopter-explained)、[No Film School: split diopter](https://nofilmschool.com/split-diopter-shot)、[In Depth Cine](https://www.indepthcine.com/videos/5-unusual-shots)

### C03 Dutch Angle｜`ANGLE_DUTCH_8` / `ANGLE_DUTCH_15`
- **含意**：地平线倾斜 = 世界失序、心理失衡、权力不对等。
- **用法**：8° 轻度不安；15° 明显病态；配合低机位强化压迫。全片少量，回正要有叙事动机。
- **组合/参数**：`ANGLE_DUTCH_8 + HEIGHT_LOW` 或 `ANGLE_DUTCH_15 + LENS_24MM`。
- **风险**：过度使用变风格噪音；水平参照物穿帮；观众会先注意“歪”而不是戏。
- **来源**：[In Depth Cine](https://www.indepthcine.com/videos/5-unusual-shots)

### C04 Snorricam｜`RIG_SNORRICAM`
- **含意**：摄影机绑在角色身上，人物钉在画面中心，世界绕着转；主观眩晕、被自己困住。
- **用法**：奔跑、醉酒、恐慌、精神崩解；人物“稳定”反衬环境失控。也可反装做背后主观视角。
- **组合/参数**：`RIG_SNORRICAM + HEIGHT_CHEST + LENS_18MM`；短焦、轻机身、短时长。
- **风险**：装置入画、晃动过强、观众生理不适；不适合长对白和精细表演。
- **来源**：[In Depth Cine](https://www.indepthcine.com/videos/5-unusual-shots)、[Snorricam 官方](https://www.snorricam.com/)、[DFI: Snorricam](https://www.dfirentals.com/news/what-is-a-snorricam-darren-aronofsky-body-mounted-camera)

### C05 Lens Whacking / Free Lensing｜`LENS_FREE`
- **含意**：镜头离开机身，光从缝隙漏进来；世界像梦、记忆、幻觉，边缘融化。
- **用法**：闪回、主观、转场、MV；轻微 tilt-shift + 漏光 + 局部虚焦，不要全片用。
- **组合/参数**：`LENS_FREE + LENS_35MM + FOCUS_DEEP`；短焦、手持、浅景深。
- **风险**：不可重复、曝光失控、漏光过曝；正式叙事镜头慎用，必须多拍备选。
- **来源**：[CineD: lens whacking](https://www.cined.com/lens-whacking-how-to-create-stunning-in-camera-effects-part-1/)、[No Film School: lens whacking](https://nofilmschool.com/2018/06/lens-whacking-101-how-create-interesting-camera-effects-detaching-your-lens)

### C06 Shutter Drag｜`SHUTTER_360`
- **含意**：快门开角大于 180°，运动拖尾；时间被拉长，速度、慌乱、药物感。
- **用法**：打斗、追逐、奔跑、夜店；静止主体 + 流动背景，或反向。
- **组合/参数**：`SHUTTER_360 + MOVE_HANDHELD + LENS_24MM`；24fps，开角 270–360°。
- **风险**：动作糊成一团、频闪；需要读清招式时禁用。
- **来源**：[No Film School: shutter drag](https://nofilmschool.com/shutter-drag-action)、[Swarmify: shutter speed](https://swarmify.com/blog/shutter-speed-for-video/)

### C07 Probe Lens｜`LENS_PROBE`
- **含意**：镜头像昆虫/针管，进入人进不去的尺度；物体巨大、空间异化。
- **用法**：武器纹理、眼睛、伤口、桌面、水下、门缝；一镜从宏观到微观。
- **组合/参数**：`LENS_PROBE + FOCUS_DEEP`；T/14 左右，需要强光。
- **风险**：光衰大、景深浅、移动慢；不适合快速动作；镜头前端可能入画。
- **来源**：[In Depth Cine](https://www.indepthcine.com/videos/5-unusual-shots)、[Panavision Frazier](https://www.panavision.com/camera-and-optics/optics/product-detail/flsc-frazier-lens-system)、[DFI: macro](https://dfirentals.com/news/macro-cinematography-explained-bugs-bullets-water-drops-beauty-shots)

### C08 Periscope / 360 Roll｜`MOVE_ROLL_360`
- **含意**：镜头前端可旋转，画面绕光轴翻滚；重力感消失，现实翻转。
- **用法**：坠落、梦境、太空、角色失去方向；也可贴地做超低机位。
- **组合/参数**：`MOVE_ROLL_360 + LENS_18MM`；前端旋转，机身不动。
- **风险**：眩晕、构图失锚；必须明确旋转方向和叙事动机。
- **来源**：[Panavision Frazier](https://www.panavision.com/camera-and-optics/optics/product-detail/flsc-frazier-lens-system)、[In Depth Cine](https://www.indepthcine.com/videos/5-unusual-shots)

### C09 Whip Pan｜`MOVE_WHIP`
- **含意**：快速横摇，画面拉成运动模糊；暴力换焦、隐藏剪辑。
- **用法**：对话转场、打斗换目标、喜剧节奏；A 甩到 B，B 再甩回 A。
- **组合/参数**：`MOVE_WHIP + SHUTTER_180`；甩动 6–12 帧。
- **风险**：观众丢失空间；滥用像转场特效；声音必须跟上。
- **来源**：[StudioBinder: camera movements](https://www.studiobinder.com/blog/different-types-of-camera-movements-in-film/)、[MasterClass: camera moves](https://www.masterclass.com/articles/guide-to-camera-moves)

### C10 Crash Zoom / Snap Zoom｜`MOVE_SNAP_ZOOM`
- **含意**：瞬间从广角砸到特写；注意力被暴力钉住。
- **用法**：发现、惊吓、威胁、喜剧；一个镜头只用一次。
- **组合/参数**：`MOVE_SNAP_ZOOM + LENS_24-100MM`；0.2–0.5 秒，硬停。
- **风险**：廉价电视感；无动机像炫技；不要和推轨混淆。
- **来源**：[DFI: crash zoom](https://www.dfirentals.com/news/what-is-a-crash-zoom)、[ScreenWeaver: crash zoom](https://www.screenweaver.ai/pt/film-techniques/camera-movement/crash-zoom)

### C11 One-Point Perspective｜`COMP_ONE_POINT`
- **含意**：所有线汇聚到消失点；命运、走廊、不可逃避。
- **用法**：走廊、长桌、道路、队列；人物放在消失点，或故意破坏它。
- **组合/参数**：`COMP_ONE_POINT + LENS_24MM/35MM + HEIGHT_EYE`。
- **风险**：静态呆板；消失点无意义；与对称构图重复。
- **来源**：[Fiveable: composition](https://fiveable.me/advanced-cinematography/unit-3/rule-thirds-compositional-techniques/study-guide/NqLWTAzLsY3HQo1j)、[Variety: Lightyear](https://variety.com/2022/film/news/film-noir-inspired-lightyears-cinematography-1235298768/)

### C12 Negative Space｜`COMP_NEGATIVE_SPACE`
- **含意**：大量空白压住主体；孤独、渺小、威胁在画外。
- **用法**：对峙、等待、失落；空白方向必须有“看”的理由。
- **组合/参数**：`COMP_NEGATIVE_SPACE + LENS_35MM + HEIGHT_EYE`。
- **风险**：空而无张力；构图失衡被误读为失误。
- **来源**：[Fiveable: composition](https://fiveable.me/advanced-cinematography/unit-3/rule-thirds-compositional-techniques/study-guide/NqLWTAzLsY3HQo1j)、[Pixflow: visual storytelling](https://pixflow.net/blog/cinematography-techniques-visual-storytelling-guide/)

### C13 Frame-in-Frame｜`COMP_FRAME_IN_FRAME`
- **含意**：门、窗、镜子、拱门二次框住人物；被困、被监视、内省。
- **用法**：门口权力关系、窥视、审判；内框形状要与情绪一致。
- **组合/参数**：`COMP_FRAME_IN_FRAME + FOCUS_DEEP + HEIGHT_EYE`。
- **风险**：装饰性套框；内框切头；层数太多。
- **来源**：[StudioBinder: frame within a frame](https://www.studiobinder.com/blog/what-is-a-frame-within-a-frame-definition/)、[Whistling Woods: framing](https://warp.whistlingwoods.net/docs/coursenotes/Film%20Analysis%20-%20Cinematography.pdf)

### C14 Silhouette｜`COMP_SILHOUETTE`
- **含意**：主体全黑贴亮背景；匿名、神话、威胁、告别。
- **用法**：入口、山脊、门口、火光；轮廓必须可读。
- **组合/参数**：`COMP_SILHOUETTE + LIGHT_BACK + LIGHT_NEG_FILL`。
- **风险**：脸和情绪全丢；轮廓粘连；背景不够亮。
- **来源**：[No Film School: film theory](https://nofilmschool.com/film-theory)、[Fiveable: lighting](https://library.fiveable.me/film-history-and-form/unit-9/lighting-techniques/study-guide/ZqpTyC4pt7Pevz1p)

### C15 Infrared / False Color｜`LOOK_IR`
- **含意**：叶绿素变白、皮肤变瓷、天空变黑；世界像异星、亡灵、道德反转。
- **用法**：异世界、梦境、暴力高潮、反派领域；全片或段落使用。
- **组合/参数**：`LOOK_IR + LIGHT_HARD_SUN`；IR pass filter，白平衡偏移。
- **风险**：肤色/服装失控；与身份锚冲突；不是常规镜头。
- **来源**：[Kolari: Dune 2 infrared](https://kolarivision.com/how-to-achieve-the-infrared-harkonnen-effect-in-dune-part-two/)、[Hollywood Reporter: Dune 2](https://www.hollywoodreporter.com/movies/movie-videos/dune-2-denis-villeneuve-cinematography-house-harkonnen-1236090251/)

### C16 Split Screen｜`COMP_SPLIT_SCREEN`
- **含意**：两个空间同时存在；平行、对照、电话两端、监视。
- **用法**：通话、双线、对比；分割线要有叙事意义。
- **组合/参数**：`COMP_SPLIT_SCREEN + MOVE_STATIC`；两边匹配视线/光线/景别。
- **风险**：像会议录像；两边画质/色温不匹配；观众不知道看哪。
- **来源**：[BFI: Man with a Movie Camera](https://www.bfi.org.uk/features/5-wonderful-effects-man-with-movie-camera-how-theyre-still-inspiring-filmmakers-today)

### C17 Long Take / Oner｜`MOVE_LONG_TAKE`
- **含意**：不剪断的现实；时间连续，紧张累积，观众无处逃。
- **用法**：打斗、后台、战争、追逐；调度优先于运镜，用走位和遮挡换景。
- **组合/参数**：`MOVE_LONG_TAKE + MOVE_HANDHELD/STEADICAM + FOCUS_DEEP`。
- **风险**：模型时长限制；走位穿帮；无剪接导致节奏平。
- **来源**：[CineD: long take](https://www.cined.com/how-to-create-a-suspenseful-long-take-with-movie-tv-scene-examples/)、[Television Academy: the oner](https://www.televisionacademy.com/features/emmy-magazine/articles/netflix-adolescence-the-oner)、[BFI: Victoria](https://www.bfi.org.uk/sight-and-sound/reviews/film-week-victoria)

### C18 Ground-Level Worm's-Eye｜`HEIGHT_GROUND`
- **含意**：摄影机贴地向上看；人物像纪念碑/威胁，天空和建筑压迫。
- **用法**：对峙、入场、权力宣告；前景地面纹理要强。
- **组合/参数**：`HEIGHT_GROUND + LENS_14MM/18MM + COMP_FG_OCCLUSION`。
- **风险**：脸变形、脚被裁、空间失真；不适合亲密对话。
- **来源**：[In Depth Cine](https://www.indepthcine.com/videos/5-unusual-shots)

---

## B. 特色打光 18 种

### L01 Chiaroscuro｜`LIGHT_CHIAROSCURO`
- **含意**：明暗强对比，形体从黑暗里被“雕刻”出来；道德/心理冲突。
- **用法**：noir、审讯、内心戏；侧光 45–90°，暗部保留细节。
- **参数/组合**：key 侧光，fill 极少，ratio 8:1–16:1；`LIGHT_CHIAROSCURO + LIGHT_NEG_FILL`。
- **风险**：暗部死黑；只照亮半边脸。
- **来源**：[No Film School: lighting](https://nofilmschool.com/lighting-techniques-in-film)、[Adobe: low-key](https://www.adobe.com/ca/creativecloud/video/discover/low-key-vs-high-key-lighting.html)

### L02 Low-Key Hard Key｜`LIGHT_LOW_KEY`
- **含意**：大面积黑 + 硬光；危险、匮乏、悬疑。
- **用法**：惊悚、黑帮、夜戏；小光源硬光，负 fill。
- **参数/组合**：1–2 盏，ratio 8:1+；`LIGHT_LOW_KEY + LIGHT_HARD_KEY`。
- **风险**：欠曝、噪点；主体与背景粘。
- **来源**：[No Film School](https://nofilmschool.com/lighting-techniques-in-film)、[Adobe](https://www.adobe.com/ca/creativecloud/video/discover/low-key-vs-high-key-lighting.html)

### L03 High-Key Soft｜`LIGHT_HIGH_KEY`
- **含意**：低对比、亮、少阴影；纯真、喜剧、临床、广告。
- **用法**：回忆、梦境、讽刺；大柔光 + 白墙反弹。
- **参数/组合**：ratio 2:1；`LIGHT_HIGH_KEY + LIGHT_SOFT`。
- **风险**：平、无体积；与冷峻主题冲突。
- **来源**：[No Film School](https://nofilmschool.com/lighting-techniques-in-film)、[Adobe](https://www.adobe.com/ca/creativecloud/video/discover/low-key-vs-high-key-lighting.html)

### L04 Rembrandt｜`LIGHT_REMBRANDT`
- **含意**：暗侧脸颊留三角光；内向、画家式、重量。
- **用法**：肖像、独白、审讯；key 45° 侧 + 45° 高。
- **参数/组合**：三角宽度不超过眼睛；`LIGHT_REMBRANDT + LIGHT_NEG_FILL`。
- **风险**：三角过大变 split；鼻影断。
- **来源**：[Spektrum: portrait patterns](https://www.spektrumphoto.com/en/articles/portrait-lighting-patterns/)、[DFI: Rembrandt](https://www.dfirentals.com/news/what-is-rembrandt-lighting-loop-butterfly-split-broad-short)

### L05 Split Lighting｜`LIGHT_SPLIT`
- **含意**：脸一半亮一半黑；人格分裂、隐瞒、双面。
- **用法**：反派、欺骗、内心冲突；key 90° 侧。
- **参数/组合**：ratio 8:1+；`LIGHT_SPLIT + LIGHT_NEG_FILL`。
- **风险**：暗侧全丢；演员眼睛无光。
- **来源**：[Spektrum](https://www.spektrumphoto.com/en/articles/portrait-lighting-patterns/)、[Filmlifestyle](https://filmlifestyle.com/portrait-lighting-setup-guide/)

### L06 Underlighting｜`LIGHT_UNDER`
- **含意**：光从下往上；不自然、恐怖、童年手电。
- **用法**：怪物、鬼、篝火、反派揭示；低角度柔光/火源。
- **参数/组合**：低机位 practical；`LIGHT_UNDER + LIGHT_FIRE`。
- **风险**：像鬼片；鼻孔/下巴阴影过重。
- **来源**：[Fiveable: lighting](https://library.fiveable.me/film-history-and-form/unit-9/lighting-techniques/study-guide/ZqpTyC4pt7Pevz1p)、[ScreenWeaver: lighting](https://www.screenweaver.ai/pt/film-techniques/lighting)

### L07 Top Light｜`LIGHT_TOP`
- **含意**：顶光下眼窝黑；审判、疲惫、权力。
- **用法**：审讯、王座、地牢；顶光 + 小 fill。
- **参数/组合**：ratio 4:1–8:1；`LIGHT_TOP + LIGHT_HARD_KEY`。
- **风险**：眼窝全黑；脖子阴影。
- **来源**：[No Film School](https://nofilmschool.com/lighting-techniques-in-film)、[ScreenWeaver](https://www.screenweaver.ai/pt/film-techniques/lighting)

### L08 Backlight / Silhouette｜`LIGHT_BACK`
- **含意**：主体变黑，边缘发光；神秘、神圣、威胁。
- **用法**：入口、告别、神话；强背光 + 负 fill。
- **参数/组合**：背景比主体亮 2–3 档；`LIGHT_BACK + LIGHT_NEG_FILL + COMP_SILHOUETTE`。
- **风险**：失去表情；轮廓不清晰。
- **来源**：[No Film School](https://nofilmschool.com/lighting-techniques-in-film)、[No Film School: film theory](https://nofilmschool.com/film-theory)

### L09 Practical-Only｜`LIGHT_PRACTICAL`
- **含意**：光源都在画面里；真实、在场、窥视。
- **用法**：室内、街道、酒吧；台灯/电视/霓虹/车灯。
- **参数/组合**：控制色温和闪烁；`LIGHT_PRACTICAL + LIGHT_WINDOW`。
- **风险**：色温乱、频闪、亮度不够。
- **来源**：[No Film School](https://nofilmschool.com/lighting-techniques-in-film)

### L10 Sodium Vapor｜`LIGHT_SODIUM`
- **含意**：橙黄/绿黄街灯；旧城市、记忆、衰败、夜归。
- **用法**：街道、停车场、旧街区；与冷蓝月光对撞。
- **参数/组合**：约 2000–2200K，偏绿；`LIGHT_SODIUM + LIGHT_COLOR_CONTRAST`。
- **风险**：肤色变橙/绿；与 LED 混用脏。
- **来源**：[Filmmakers Academy: Joker](https://www.filmmakersacademy.com/look-of-joker/)、[IndieFilmHustle: Ad Astra](https://indiefilmhustle.com/tag/ad-astra/)

### L11 Neon / Gel Contrast｜`LIGHT_NEON`
- **含意**：高饱和红/蓝/粉；欲望、人造、都市异化。
- **用法**：夜店、赛博、霓虹招牌；主色 + 补色对撞。
- **参数/组合**：红/蓝/品红，负 fill；`LIGHT_NEON + LIGHT_COLOR_CONTRAST`。
- **风险**：肤色塑料；颜色溢出；太多色。
- **来源**：[Criterion: The Neon Demon](https://www.the-criterion.com/V16/n5/2025165142.pdf)、[ScreenWeaver: neon](https://www.screenweaver.ai/ja/film-techniques/lighting/neon-lighting)

### L12 Moonlight Blue｜`LIGHT_MOON`
- **含意**：冷蓝、低照度；距离、神话、孤独。
- **用法**：夜景、屋顶、雪地；冷蓝 key + 银 rim。
- **参数/组合**：5600–7000K 偏蓝，低强度；`LIGHT_MOON + LIGHT_BACK`。
- **风险**：太蓝假；暗部死黑。
- **来源**：[No Film School](https://nofilmschool.com/lighting-techniques-in-film)

### L13 Firelight / Candle｜`LIGHT_FIRE`
- **含意**：暖、跳动、亲密/原始；人物被火照亮。
- **用法**：篝火、烛光、仪式；单一暖源 + 暗背景。
- **参数/组合**：1800–2200K，flicker；`LIGHT_FIRE + LIGHT_UNDER`。
- **风险**：闪烁不连续；曝光跳。
- **来源**：[No Film School: practical](https://nofilmschool.com/lighting-techniques-in-film)

### L14 Negative Fill｜`LIGHT_NEG_FILL`
- **含意**：用黑旗吸走反弹光；加大光比、雕塑脸。
- **用法**：冷峻、硬汉、白墙环境；放在摄影机侧暗部。
- **参数/组合**：黑旗/黑布，降 1–2 档；`LIGHT_NEG_FILL + LIGHT_CHIAROSCURO`。
- **风险**：暗部死黑；过度脏。
- **来源**：[Neil Oseman: negative fill](https://neiloseman.com/what-is-negative-fill-and-how-do-you-use-it/)

### L15 Motivated Window Light｜`LIGHT_WINDOW`
- **含意**：光来自窗/门/屏幕；自然、希望、窥视。
- **用法**：室内日戏、医院、家；窗光 + 反弹。
- **参数/组合**：柔光靠近窗，色温按时间；`LIGHT_WINDOW + LIGHT_SOFT`。
- **风险**：窗外过曝；方向乱。
- **来源**：[No Film School](https://nofilmschool.com/lighting-techniques-in-film)

### L16 Expressionist Shadow｜`LIGHT_EXPRESSIONIST`
- **含意**：影子形状夸张、投射在墙上；心理扭曲、表现主义。
- **用法**：恐怖、梦境、舞台化；硬光 + 遮片/百叶窗。
- **参数/组合**：硬光 + gobo；`LIGHT_EXPRESSIONIST + ANGLE_DUTCH_15`。
- **风险**：卡通；影子抢戏。
- **来源**：[Fiveable: expressionistic lighting](https://library.fiveable.me/film-history-and-form/unit-9/lighting-techniques/study-guide/ZqpTyC4pt7Pevz1p)

### L17 Color Contrast｜`LIGHT_COLOR_CONTRAST`
- **含意**：两个色温世界对撞；分裂、对立、类型信号。
- **用法**：商业片、夜戏、双人关系；冷背景 + 暖肤色。
- **参数/组合**：背景 5600K+，主体 3200K；`LIGHT_COLOR_CONTRAST + LIGHT_NEG_FILL`。
- **风险**：俗套；肤色过橙。
- **来源**：[Filmmakers Academy: Joker](https://www.filmmakersacademy.com/look-of-joker/)、[Adobe](https://www.adobe.com/ca/creativecloud/video/discover/low-key-vs-high-key-lighting.html)

### L18 Hard Sun / No Fill｜`LIGHT_HARD_SUN`
- **含意**：直射烈日、硬阴影；残酷、暴露、无法躲藏。
- **用法**：西部、沙漠、审判；中午顶光/侧光。
- **参数/组合**：5600K，ratio 16:1；`LIGHT_HARD_SUN + LIGHT_NEG_FILL`。
- **风险**：眯眼；高光溢出。
- **来源**：[No Film School: hard light](https://nofilmschool.com/lighting-techniques-in-film)

---

## C. 12 组直接可用的组合配方

| # | 意图 | 镜头组合 | 打光组合 | 用法一句话 |
|---|---|---|---|---|
| 1 | 冷峻对峙/权力压迫 | `LENS_14MM + HEIGHT_GROUND + COMP_FG_OCCLUSION` | `LIGHT_HARD_KEY + LIGHT_NEG_FILL + LIGHT_MOON` | 前景压暗、主体被冷 rim 勾出，背景人物像纪念碑 |
| 2 | 认知崩塌/创伤 | `MOVE_DOLLY_ZOOM + FOCUS_DEEP` | `LIGHT_SPLIT + LIGHT_NEG_FILL` | 脸一半黑，背景透视被拉走 |
| 3 | 被监视/秘密并置 | `COMP_SPLIT_DIOPTER + FOCUS_DEEP` | `LIGHT_LOW_KEY + LIGHT_PRACTICAL` | 前景证据与背景人物同时清晰 |
| 4 | 都市异化/夜游 | `LENS_24MM + MOVE_HANDHELD + COMP_NEGATIVE_SPACE` | `LIGHT_NEON + LIGHT_SODIUM` | 红蓝霓虹与橙黄街灯对撞 |
| 5 | 审判/权力俯视 | `HEIGHT_OVERHEAD + COMP_SYMMETRY` | `LIGHT_TOP + LIGHT_HARD_KEY` | 顶光压眼窝，人物变小 |
| 6 | 暴力冲击/发现 | `MOVE_SNAP_ZOOM + SHUTTER_360` | `LIGHT_HARD_KEY + LIGHT_NEG_FILL` | 瞬间砸到脸，背景拖尾 |
| 7 | 两个世界/双人分裂 | `COMP_SPLIT_DIOPTER` 或 `COMP_SPLIT_SCREEN` | `LIGHT_COLOR_CONTRAST` | 冷背景 vs 暖主体，或左右两色温 |
| 8 | 非人视角/武器细节 | `LENS_PROBE + FOCUS_DEEP` | `LIGHT_HARD_KEY + LIGHT_BACK` | 物体巨大，边缘发光 |
| 9 | 失控/醉酒/恐慌 | `RIG_SNORRICAM + LENS_18MM` | `LIGHT_NEON + ANGLE_DUTCH_15` | 人物钉在中心，世界旋转 |
| 10 | 神话入场/告别 | `COMP_SILHOUETTE + HEIGHT_GROUND` | `LIGHT_BACK + LIGHT_NEG_FILL` | 全黑轮廓，背景过曝 |
| 11 | 长镜头压迫/一镜到底 | `MOVE_LONG_TAKE + FOCUS_DEEP` | `LIGHT_PRACTICAL + LIGHT_WINDOW` | 跟着人物穿过多个空间 |
| 12 | 异界/亡灵/道德反转 | `LOOK_IR + COMP_NEGATIVE_SPACE` | `LIGHT_HARD_SUN + LIGHT_NEG_FILL` | 红外白叶、黑天、瓷皮肤 |

---

## D. 场景级使用规则（P0）

1. **每场至少 3 种装置**：至少覆盖“机位/运动/构图/焦点”中的三类；不能整场只有 `MOVE_PUSH_SLOW` + `HEIGHT_EYE` + `COMP_CENTER`。
2. **同一组合 ≤40%**：同一 `LENS + HEIGHT + MOVE + COMP` 组合，在一个场景内不得超过镜头数的 40%。
3. **大胆组合先关键帧**：`LOOK_IR`、`RIG_SNORRICAM`、`LENS_FREE`、`MOVE_ROLL_360`、`COMP_SPLIT_DIOPTER`、`MOVE_DOLLY_ZOOM` 必须先出关键帧；关键帧不过 G4，不进 H3。
4. **灯光必须有来源**：每个 `lighting_id` 写清 key/fill/rim/背景/前景/practical/色温/光比；平光、无来源、前景与主体同亮，判未设计。
5. **冷主题默认配方**：硬侧后 key 5600–6500K、负 fill、8:1 以上、冷 rim、前景压暗 2–3 档、一个暖色 practical、低黑位。
6. **不要连续两部片用同一套**：同一导演/同一项目内，至少保留 20% 的镜头使用非默认装置；否则视为风格停滞。
7. **与叙事绑定**：每条标签必须能回答“它改变了什么信息/权力/情绪/空间”。答不出就删。
8. **与模型能力绑定**：H3 不支持真实变焦/机械运动时，用“构图变化 + 主体运动 + 剪辑”模拟，不得在提示词里写模型做不到的机械动作。

---

## E. 参考视频入库字段

用户给参考视频/截图时，REF-16 必须登记：

```csv
ref_id,source_url,access_date,timecode_in,timecode_out,shot_id,lens_tag,height_tag,angle_tag,move_tag,comp_tag,focus_tag,lighting_tag,meaning_cn,usage_note,license_status
```

- `meaning_cn`：这个镜头语言到底在表达什么，不是“好看/高级”。
- `usage_note`：可复用到哪类场景，需要什么前置条件。
- `license_status`：`user_provided / licensed / link_only / unknown`；`unknown` 不得进正式生产。
- 截图必须带原片时间码；只存图不记时间码，视为未入库。

---

## F. 禁止与误用

- 全片只有慢推、过肩、焦点远到近；
- 用 dutch 代替调度，用 dolly zoom 代替表演；
- 无来源的平光、前景与主体同亮、色温随机漂移；
- 把 `LOOK_IR` 当普通滤镜，导致肤色/服装身份锚失效；
- 把 `RIG_SNORRICAM`、`LENS_FREE`、`MOVE_ROLL_360` 用在需要精确对白/口型的镜头；
- 未在关键帧验证就烧 H3；
- 参考视频无来源、无时间码、无许可。

---

## G. 来源

检索日期：2026-12-10。以下为二级资料；具体影片事实需回原片抽帧核对。

- [Adobe: dolly zoom](https://www.adobe.com/uk/creativecloud/video/production/cinematography/camera-shots-and-angles/dolly-zoom-shot.html)
- [Adobe: low-key vs high-key](https://www.adobe.com/ca/creativecloud/video/discover/low-key-vs-high-key-lighting.html)
- [MasterClass: camera moves](https://www.masterclass.com/articles/guide-to-camera-moves)
- [MasterClass: split diopter](https://www.masterclass.com/articles/split-diopter-explained)
- [StudioBinder: camera movements](https://www.studiobinder.com/blog/different-types-of-camera-movements-in-film/)
- [StudioBinder: frame within a frame](https://www.studiobinder.com/blog/what-is-a-frame-within-a-frame-definition/)
- [No Film School: lighting techniques](https://nofilmschool.com/lighting-techniques-in-film)
- [No Film School: split diopter](https://nofilmschool.com/split-diopter-shot)
- [No Film School: lens whacking](https://nofilmschool.com/2018/06/lens-whacking-101-how-create-interesting-camera-effects-detaching-your-lens)
- [No Film School: shutter drag](https://nofilmschool.com/shutter-drag-action)
- [No Film School: film theory](https://nofilmschool.com/film-theory)
- [In Depth Cine: 5 unusual shots](https://www.indepthcine.com/videos/5-unusual-shots)
- [CineD: lens whacking](https://www.cined.com/lens-whacking-how-to-create-stunning-in-camera-effects-part-1/)
- [CineD: long take](https://www.cined.com/how-to-create-a-suspenseful-long-take-with-movie-tv-scene-examples/)
- [Panavision Frazier lens](https://www.panavision.com/camera-and-optics/optics/product-detail/flsc-frazier-lens-system)
- [DFI: Snorricam](https://www.dfirentals.com/news/what-is-a-snorricam-darren-aronofsky-body-mounted-camera)
- [DFI: crash zoom](https://www.dfirentals.com/news/what-is-a-crash-zoom)
- [DFI: Rembrandt/loop/butterfly/split](https://www.dfirentals.com/news/what-is-rembrandt-lighting-loop-butterfly-split-broad-short)
- [DFI: macro](https://dfirentals.com/news/macro-cinematography-explained-bugs-bullets-water-drops-beauty-shots)
- [Snorricam 官方](https://www.snorricam.com/)
- [Kolari: Dune 2 infrared](https://kolarivision.com/how-to-achieve-the-infrared-harkonnen-effect-in-dune-part-two/)
- [Hollywood Reporter: Dune 2](https://www.hollywoodreporter.com/movies/movie-videos/dune-2-denis-villeneuve-cinematography-house-harkonnen-1236090251/)
- [BFI: Man with a Movie Camera](https://www.bfi.org.uk/features/5-wonderful-effects-man-with-movie-camera-how-theyre-still-inspiring-filmmakers-today)
- [BFI: Victoria](https://www.bfi.org.uk/sight-and-sound/reviews/film-week-victoria)
- [Television Academy: the oner](https://www.televisionacademy.com/features/emmy-magazine/articles/netflix-adolescence-the-oner)
- [Neil Oseman: negative fill](https://neiloseman.com/what-is-negative-fill-and-how-do-you-use-it/)
- [Spektrum: portrait lighting patterns](https://www.spektrumphoto.com/en/articles/portrait-lighting-patterns/)
- [Filmmakers Academy: Joker](https://www.filmmakersacademy.com/look-of-joker/)
- [IndieFilmHustle: Ad Astra](https://indiefilmhustle.com/tag/ad-astra/)
- [Fiveable: lighting](https://library.fiveable.me/film-history-and-form/unit-9/lighting-techniques/study-guide/ZqpTyC4pt7Pevz1p)
- [Fiveable: composition](https://fiveable.me/advanced-cinematography/unit-3/rule-thirds-compositional-techniques/study-guide/NqLWTAzLsY3HQo1j)
- [Variety: Lightyear](https://variety.com/2022/film/news/film-noir-inspired-lightyears-cinematography-1235298768/)
- [Pixflow: visual storytelling](https://pixflow.net/blog/cinematography-techniques-visual-storytelling-guide/)
- [Whistling Woods: framing](https://warp.whistlingwoods.net/docs/coursenotes/Film%20Analysis%20-%20Cinematography.pdf)
- [Criterion: The Neon Demon](https://www.the-criterion.com/V16/n5/2025165142.pdf)
- [ScreenWeaver: neon](https://www.screenweaver.ai/ja/film-techniques/lighting/neon-lighting)
