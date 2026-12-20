# 制作笔记 / Editing notes

[项目说明](../README.md) · [Project notes](../README.en.md)　｜　[片尾印版 / Covers](covers.md) · [入场对照 / Comparison](entry.html)

按工程帧或播放帧找到对应图层，再查阅配音、渲染和版本对照命令。

Find a layer by edit or playback frame, then choose an audio, render or comparison command.

## 找到图层 / Find the layer

| 工程 F | 播放 P | 改什么 / What to edit | 入口 / Source |
| --- | --- | --- | --- |
| 44, 107, 143, 260, 457 | 35, 98, 134, 251, 448 | 镜头路程、入出切线 / Camera paths | [运镜](../project/wind11.py) · [分镜表](../project/film.py) |
| 77 | 68 | 纸页与内层云的错时 / Pane and cloud | [纸页](../project/pane12.py) · [开口与光影](../project/wings7.py) |
| 795–809 | 786–800 | 火焰与狮王交接 / Flame transfer | [折痕与火焰](../project/drift7.py) · [狮王](../project/kings4.py) |
| 841–866 | 832–857 | 肘部、前臂、掌面、纸鹤离掌 / Elbow, palm, crane | [手部](../project/hand6.py) · [纸鹤](../project/paper6.py) |
| 867–897 | 858–888 | 手仍向上，镜头把手带出画面 / Hold through camera exit | [手部](../project/hand6.py) · [肩头暗墨](../project/shaders/sanctum.frag) · [掌面](../project/shaders/palm.frag) |
| 1055–1061 | 1046–1052 | 折角与印痕 / Crease and wake | [折角轨迹](../project/streak12.py) · [lighting_d](../project/lighting_d.py) |
| 1064 | 1055 | 花心、右下题签 / Flower and label | [GARDEN, caption](../project/streak12.py) · [花眼](../project/zenith7.py) |
| 1092–1093 | 1083–1084 | 红心与金环 / Handoff | [移动轨迹](../project/r4move.py) · [splice](../project/splice.py) |
| 1126–1169 | 1117–1160 | 最后一镜、两种构图 / End shot and covers | [片尾印版](../project/post7.py) · [封面排版](../project/covers13.py) |

优先用原工程帧定位修改。主角的局部姿势、母层运动、镜头和开口分别求值。修改元素入场时先将 F1077 后的位置作为约束，核对前后两版开口列，再去检查同一时刻的实帧。改完前段也要回看片尾，因为小窗和反射会重新读入前面的图层。

Use edit frames for modifications. For a local entrance change, compare aperture controls and the projected positions from F1077 onward. Then check what is visible at the same presentation times. Recheck later reflections and embedded prints after an earlier scene changes.

## 时间与声音 / Time and audio

F、P 从零计。工程 F0 等于原曲 162 秒。成片 `P = F - 9`，片内秒数 `P / 30`，源曲秒数 `162 + F / 30`。裁切范围是左闭右开。第一帧 P0，末帧 P1160。原曲 03:21.000 是结束边界。

The master retains 39 seconds. The print drops nine frames and the corresponding 13,230 stereo sample frames at 44,100 Hz. The final length is 1,706,670 stereo sample frames. The output gain is −4.75 dB. A raised-cosine fade starts at F1132 and reaches silence 20 ms before the boundary. See [finish.py](../project/finish.py) and [audio assembly](../project/soundtrack13.py).

1. 默认 `all` 产生无声母版与无声 MP4。提供 `--music` 时只读取选定的 39 秒。优先使用 44.1 kHz 双声道 PCM16 原文件。其他可识别的单声道和双声道源会转为该格式。临时音频随任务退出清理。
2. 快速配音用 `dub --video 现有成片 --music 原曲`，只接受已经正确剪头的 1080p30、38.700 秒版本。工具检查画面包数量和显示时间，不能仅凭片长判断音乐版本是否相同。已有定剪可免去完整重渲染。
3. 更换录音时，`--music` 保持画面和节拍控制不变。确要重新分析新音轨，请在独立工作副本运行 `python project/score.py --extract ../song.flac` 和 `python project/spectrum.py`。这会生成本地音频和更新节拍数据。公开前从干净目录重新导出。

Without `--music`, renders are video-only. Local dubbing copies the trimmed picture stream, adding a separately supplied track. It does not change the baked visual controls. The optional analysis commands in step 3 write private audio and replace the band data. Use a working copy for those edits.

## 常用命令 / Render jobs

在工程目录用 PowerShell 执行以下命令。先激活装有[完整依赖](../project/requirements-studio.txt)的环境。

Run these PowerShell commands in the project folder with the studio environment activated.

```powershell
$build = (Get-Item -Path "./project/make*.py").FullName
$dest = "../iris-output"
python $build preview --dest $dest --start 1035 --end 1107
python $build measure --dest $dest
python $build master --dest $dest
python $build encode --dest $dest
python $build review --dest $dest
```

- **preview** 快速构图，半开区间内的工程帧，不执行发行剪头。Quick draft with an exclusive end frame.
- **measure** 只量工程姿态与投影。可见性另查视频。Measures rig and projected tracks only.
- **master** 将无损画面写入文件名以 `_RGB.mkv` 结尾的母版，`RGB.json` 逐帧核对定剪基线。开启音乐后母版也会带音频。Renders the full RGB master and compares per-frame digests.
- **encode** 读取同一 `--dest` 的母版，完整双遍压制。需要配乐时再次显式指定 `--music`。Reads the master in the same destination. Supply music again for a scored print.
- **review** 可加 `--video`，检查成片显示时间、亮度指纹、姿态、投影及局部色心。有声片另加相同的 `--music` 才比较音频采样。Uses the release timeline and optional local audio reference. The motion tests use the published cut as their baseline and can fail after a deliberate recut.
- **all** 依次调用 master、encode、review。不要同时启动另一重型渲染或解码。Run one heavy job at a time.
- **retrack** 会改写 controls 与 meter，适合重设运镜后在副本试验。Retimes the baked controls in the working tree.

上述命令用[工程入口](../project/make13.py)将结果写入 `../iris-output/`。纯画面导出依赖 [基础环境](../project/requirements.txt)。需要改原有文字时查看 [印字程序](../project/printshop.py) 和 [排字](../project/typesetter.py)。系统字体有差异时，先比较字形和边界。正常使用现成字版无需装字库。

## 再做一次对照 / Compare an edit

```powershell
$trial = (Get-Item -Path "./project/checks/*/fast-entry.csv").FullName
$final = (Get-Item -Path "./project/checks/*/hinge.csv").FullName
python -I ../../skills/direct-rhythm-pv/scripts/compare_entry.py $trial $final --fps 30 --track "fold=pivot_x,pivot_y@1055:1062" --carry fold --track "flower=field_x,field_y@1057:1066" --track "label=label_x@1056:1065" --carry label --lock "iris_1056,iris_1093@1047:1100" --lock "pivot_x,pivot_y,field_x,field_y,label_x@1077:1100" --audit --out ../iris-output/entry.json
```

把 `$final` 改为 `"../iris-output/review/hinge.csv"` 即可看新稿。输入用原生帧，F1055 的一步需要 F1054。跨镜连续性只对已确认的控制点声明。加 `--audit` 时若有数值不一致会同时输出轨迹与差异，并返回状态 2。参数说明见[局部测速](../../../skills/direct-rhythm-pv/guides/compare-entry.md)。`python tools/entry_data.py` 根据两张表重新生成离线曲线的数据。修改表后，演示短片及文字旁注仍需对应更新。

To test another edit, substitute its review table for the second CSV. Windows refer to step end frames. Only mark a continuous anchor with `--carry` after checking identity across the cut. With `--audit`, failed numeric locks still produce a diagnostic report and return status 2. The plotting script regenerates the embedded data from the two checked tables. Its notes and video describe the published cut.
