# Cyaegha · USAO

[English](README.en.md)

**[下载源码与 AE 时间线](../../downloads/cyaegha/Cyaegha-Source.zip?raw=true)** · [校验值](../../downloads/cyaegha/SHA256SUMS.txt) · [Cyaegha 制作 Skill](../../skills/cyaegha-pv/SKILL.md)

三份 Blender 工程独立下载，点击下表中的文件名即可获取。源码包内也提供重建这三个场景的脚本。

《Arcaea》曲目《Cyaegha》的同人 PV 工程恢复版。可以直接打开三份 Blender 场景，或在 After Effects 中按原片切点建立时间线。原始工程已清理，本包用保存下来的制作脚本和剪辑数据重建。原始 AEP、手工保存的 Blender 文件、人物立绘、Live2D、音乐、成片和渲染缓存均未收录。

要看自己拼

## 从哪里开始

| 想看什么 | 打开哪个文件 | 能做什么 |
| --- | --- | --- |
| 花廊穿行 | [Folium.blend](blender/art/Folium.blend?raw=true) | 对照花枝的错位排列和 10 台相机。第 373 帧切到花部特写，第 625 帧回到通道。 |
| 门廊衔接 | [Gate.blend](blender/art/court/Gate.blend?raw=true) | 在第 116 帧看门廊纵深，第 145 帧检查相机交接。 |
| 建筑与飘带 | [Arcades.blend](blender/art/loom/Arcades.blend?raw=true) | 从第 1、193、481 帧进入三组空间。 |
| 还原全片剪辑 | [Cyaegha_Cut.jsx](timeline/Cyaegha_Cut.jsx) | 新建 39 个连续图层。可导入自己持有的完整视频，也可用空合成。 |
| 对照音乐 | [Cyaegha_AE_Markers.jsx](timeline/Cyaegha_AE_Markers.jsx) | 在当前 60 fps 合成中添加 36 个段落、216 个切点与人声标记，另可选 113 个小节、449 拍。 |
| 研究二维转场 | [Cyaegha_Study.jsx](timeline/Cyaegha_Study.jsx) | 单独标出 12 段案例和 13 个动作落点，包括虹膜、飞牌、扇面、银色通道与唱片归位。 |

[Blender 打开与重建步骤](blender/README.md) · [AE 脚本说明](timeline/README.md) · [源码目录与缺失依赖](Rush/README.md)

## 怎么读这份工程

- 时间线按 60 fps 编排，片长约 2 分 22 秒。第 0 帧起算，截止帧不包含在镜头内。[剪辑表](timeline/cuts.csv) 同时列有 120 fps 输出帧号。相邻镜头边界连续，全长 8,537 个剪辑帧，对应 17,074 个输出帧。
- [开场细分](timeline/opening_R03.json) 来自早期 R03 的 28 个镜头和 11 组分层记录。[全片合成表](Rush/Cache/Full/src/timeline.json) 是后期制作的 39 段合成单元。两者粒度不同。
- 以银色通道为例，第 7069 至 7105 帧的半开区间跨 36 帧。对照 [切点](timeline/cues.csv)，观察方口定向、上下分离、抽掉亮线与重新汇聚如何落到同一段音乐上。分屏的用途是让画面和声音的峰值同时抵达。
- Blender 5.2 已重新打开三份场景，检查了网格、相机与帧范围。它们保留空间和关键帧，最终光色还依赖外部着色与后期。JSX 已做语法及模拟执行检查，尚未在实际 AE 中运行。源码来自多个制作阶段，无法逐帧复现成片。

## 使用范围

本包仅提供工程研究资料。曲名、游戏名、音乐、角色及相关素材的权利归各自权利人。需要媒体时，请自行准备有使用权的版本。
