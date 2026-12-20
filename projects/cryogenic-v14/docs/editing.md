# Cryogenic V14 的编辑与核验

[返回项目说明](../README.md) · [English overview](../README.en.md) · [AE 运镜台](../output/Control/README.md)

先按[镜头表](../edit/Cryogenic.csv)定位画面，再对照[定剪时间](../edit/cues_v14.json)。成片帧从 F0 起算，区间含首帧、不含结束帧。内部帧 `n = F + 26`，内部第 0 帧在原曲 67 秒处。`samples` 接受成片帧号。

## 按任务修改

| 任务 | 修改位置 | 复查方法 |
| --- | --- | --- |
| 调整 C04 文字 | [domes.py](../src/domes.py) 中的 `parent` 和 `depart` | 4.49 秒约为 F135。检查 F132–140 的上下两行与主词，核对[字组轨迹](../Diagnostics/motion14.csv)。 |
| 调整 C05 圆环 | [film.py](../src/film.py) 的 `orbital_plate` 和 [depthstage.py](../src/depthstage.py) | 6.91 秒约为 F207。对比有环与无环的画面，确认弧线被人物遮住。 |
| 调整 C06 横窗 | [nulls.py](../src/nulls.py) 控制图片与底部漂移，[movement.py](../src/movement.py) 固定蒙版。 | 核对[横窗轨迹](../Diagnostics/eye14.csv)。三维轨迹变化后运行 `bash release.sh pins` 更新 60 个投影点。 |
| 调整霜纹与扫光 | [rime.cpp](../src/rime.cpp) 为文字和整幅画面计算同一片晶体场。 | 分别设 `CRYO_RIME=0` 和 `CRYO_LIGHT=0` 查看底图。 |
| 调整单帧 | [flash.py](../src/flash.py) 和 [exposures.py](../src/exposures.py) | 对照[切点记录](../Diagnostics/cuts.json)，检查切口前一帧和切口当帧。 |
| 编辑人物 | [分层 PSD 与透明分件](../output/Cels/Parts/) | 以原尺寸把合并透明图导出到 [art/layers](../art/layers/)。AE 水下镜头另读 `05_Gravity`。若改变裁切，还要更新 [positions.json](../output/Cels/Parts/positions.json)。 |
| 重排封面 | [sleeves.py](../scripts/sleeves.py) | 两个画幅分别构图，生成图写到 `output/`，保留 [Covers](../Covers/) 内的交付版本。 |

## 检查现有工程

在工程根目录运行。文件和音视频校验用 Python 标准库、FFmpeg 和 ffprobe。AE 脚本的模拟测试另需 Node.js 18 或更新版本。在 Windows PowerShell 中可用以下命令。

```powershell
$env:PYTHONPATH = (Resolve-Path ./src).Path
python -X utf8 scripts/verify.py
node scripts/test_control14.cjs output/Control
```

Linux 下运行 `bash release.sh check` 即可做两项检查。请先检查未改动的工程，再编辑副本。修改过的文件可能不再符合交付版的原始哈希或验收阈值。

## 抽帧与渲染

建议在可写的 Linux 目录中使用 Python 3.12、g++、支持 libx264 的 FFmpeg、ffprobe 和 Node.js 18 或更新版本。首轮出帧会编译包内的 C++ 模块。系统字体从 `/usr/share/fonts/opentype` 读取。Debian 系统另需 `fonts-urw-base35`、`fonts-noto-cjk` 和 `libgl1`。依赖版本见 [requirements.txt](../requirements.txt)。

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
bash release.sh check
bash release.sh samples 135 207 259 532 --width 960
CRYO_ORBITS=0 bash release.sh samples 207 --dest output/NoOrbit
CRYO_RIME=0 bash release.sh samples 532 --dest output/NoFrost
```

默认抽帧写到 `output/Samples/`。以下命令按需单独执行。`curves` 更新曲线和分析表，`controls` 重建 JSX 与轨迹，`covers` 重绘封面，`looks` 更新五套调色表。请先备份自己编辑过的文件。

```bash
bash release.sh curves
bash release.sh controls
bash release.sh covers
bash release.sh looks
WORKERS=3 bash release.sh master
```

完整重建在 `output/` 下生成 `picture.mp4`、`Cryogenic_sync.mp4` 和 `film.mp4`。再次重建前先移走上次输出的 `Cryogenic_sync.mp4` 和 `film.mp4`。保留 `output/Control/film.mp4`，封装时会从中直接复制已对齐的 AAC 音轨。

## 核验记录

| 范围 | 结果 |
| --- | --- |
| 本次发布 | 4 份 PSD 与 38 个透明分件的 SHA-256 一致。已核验 13 个分镜、12 处切点、霜纹采样和文字交接数据，完整解码了视频与音频。 |
| 交付片码率 | 两遍 VBR 目标 9 Mbps，上限 19 Mbps。视频平均 8.975 Mbps，视频一秒峰值 14.759 Mbps，音视频合计一秒峰值 15.017 Mbps。重压结果会随编码器和参数变化。 |
| 原制作记录 | 原制作环境曾以 768 × 432、采样等级 1 对照覆盖所有镜头的 42 帧，记录为逐像素一致。另复算 218 帧三维锚点，并用母版和包内 AAC 测试全长合成与两遍压制。 |
| 验证边界 | 本次发布验证了 Node.js 模拟宿主。没有实机打开 After Effects，也未重新渲染整片。 |

发布版将 `scripts/encodes.py` 中的渲染模块导入移到编码函数内。只做文件校验时可跳过图形库和 C++ 编译。原成片、分层图版、控制数据和渲染参数均保持不变。
