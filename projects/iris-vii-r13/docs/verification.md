# 核验记录 / Reproduction checks

[项目说明](../README.md) · [Project notes](../README.en.md)　｜　[制作笔记 / Editing notes](editing.md)

以下记录对应 R13 发布版，涵盖时间基准、母版复现和入场对照。

These checks cover the R13 release timeline, master reproduction and entrance comparison.

## 时间与画面 / Timeline

工程验证环境为 Windows x64、CPython 3.13、OpenGL 4.1。渲染依赖版本见 [requirements-studio.txt](../project/requirements-studio.txt)。这里记录本次打包的实测结果。不同平台、驱动或修改过的镜头可能产生不同像素。

- **放映基准**　发布版保留 F9–1169，1161 帧，显示时刻逐帧等于 P/30。1920 × 1080，30 fps，38.700 秒。独立的无声放映副本直接保留 1161 个 H.264 压缩包。PTS、DTS、持续时长与每包内容逐一相等。实测视频 9,010,853 bit/s。
- **声音**　从本地完整歌曲取 39 秒，与从准备好的片段取 39 秒得到相同的 1,719,900 个双声道采样帧。将本地音频配回上述无声副本，1161 个视频包和 1668 个 AAC 包的内容及时间均与原带声版一致。封装文件的整体散列不同。音乐文件未随源码提供。
- **同镜对照**　[2.4 秒样片](entry-silent.mp4) 对应工程 F1035–1106，1080 × 1920，30 fps，72 个视频包与原对照视频一致，无音轨。上栏为定剪，下栏为快入。仅工程表中 F1047–1100 的区间有曲线，其他位置留空。
- **封面**　按场景 F1169 的版面分别重印。16∶9 与 4∶3 的大图尺寸为 3840 × 2160 与 2880 × 2160，详见 [参数、重印与纸底](covers.md)。

The released silent cut contains 1,161 native H.264 samples at 30 fps. Removing the soundtrack preserved every packet and timestamp. Adding a local FLAC back preserved the reference video and AAC packet payloads and times. MP4 container bytes can differ. The repository includes the 72-frame silent comparison and JPEG cover previews. The two high-resolution PNGs are separate prints.

## 母版复现 / Master reproduction

第一轮从工程 F0 开始连续绘制，1156/1170 帧与母版指纹一致，差异位于 F795–808。原有分段路径从 F795 新开渲染任务，公开工程已将这个起点写进 [render.py](../project/render.py)。该任务按当前图层重新渲染，在主渲染启动前退出。不会从发行视频补帧。

第二轮从新解压的工程运行 `all`。上述 14 帧全部与基准一致。1170 帧中 F348 有两个像素单通道相差至多 4/255，位于 y=231，x=593 和 596。单帧、连同前后帧、重复取帧复查均与基准吻合。导出的无声 H.264 视频为 9,010,053 bit/s，1161 帧时间和逐帧解码检查通过。

第三轮在另一个干净目录解压与公开版完全相同的工程文件，执行 `python project/make13.py master`。**1170/1170 个 RGB 指纹及逐帧采样数全部吻合**。这是本机的一次完整重现。不同驱动和独立取帧的结果仍应实测。压片会重新分配码率，局部色点数量和文件散列不作为跨编码器的恒定值。

**The third clean master matched all 1,170 reference RGB hashes and the sampling schedule.** This was measured on the production machine. It does not guarantee byte identity on other platforms.

The first continuous build differed in the 14 frames around the lion entry. The current renderer starts that scene in a separate sequential run. All 14 matched the original RGB hashes in the next clean build. The second complete run had a two-pixel variation on F348. Three local rechecks of F348 matched the reference. Re-encoding with rate control can change many compressed frames even when RGB differences are very small. For the original compressed samples use the separate silent screening copy.

## 改稿的证据 / Reading the edit

[快入表](../project/checks/R13/fast-entry.csv) 与 [定剪表](../project/checks/R13/hinge.csv) 来自同一镜头的两个进场版本。比较的是逐帧投影。两版遮罩开口逐行相符，F1077 起被追踪的五列位置一致。颜色取样来自各自成片，受遮挡与压缩影响。

| 层 / Layer | 取峰区间 / Window | 快入 / Trial | 定剪 / Final | 峰值变化 / Peak change |
| --- | --- | ---: | ---: | ---: |
| 折角 / Fold | F1055–1062 | 442.33 @ F1058 | 343.96 @ F1057 | −22.24% |
| 花心 / Iris | F1057–1066 | 251.06 @ F1060 | 164.30 @ F1058 | −34.56% |
| 题签横轴 / Label X | F1056–1065 | 210.49 @ F1059 | 163.50 @ F1059 | −22.32% |

本片的单位为 px/帧，取相邻帧二维距离或横轴位移的绝对值。位置由工程计算。实帧中红心与文字的充分可读时间需要单独观察。F1059 有 58 个红点，F1060 归零，F1061 才进入持续的大块红色区间。F1092 有 3523 个红点，下一帧局部归零。[手部复核](../project/checks/R13/support.csv) 中 F893 起腕侧截线被裁掉，不外推腕心。

Values are distances per native frame. The label uses the absolute horizontal step. A tracking point can move behind a mask. A colour match alone cannot establish legibility, attention or perception. The cut study measures this edit. Its peak reductions apply only to the measured shot.


## 文件和工具 / Files and tools

在未修改的工程目录执行 `python tools/check_release.py --strict`。工具核对根目录清单、工程清单和图版清单，报告缺失、额外或改动的文件。编辑后散列变化属正常现象。需要重新核对时，请用单独解压的副本。

[入场对照](entry.html)保存在本地，网页和视频可以离线使用。选择 F1064，切换投影曲线，再用方向键单步跨过 F1092 与 F1093。若要复算数据，使用[工程说明](editing.md)中的对照命令。

From an unchanged project folder, run `python tools/check_release.py --strict`. It checks the package manifest, the engine manifest and the plate checksums. Expected edits will change hashes. Use a second clean copy for comparison.

Open [the comparison](entry.html#en) locally. Select F1064, switch the displayed track and step through F1092 and F1093. The [editing notes](editing.md) contain the command to recompute the measurements.
