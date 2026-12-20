# 星を配る日 · 两种画幅的片尾印版

[项目说明](../README.md) · [Project notes](../README.en.md)　｜　[封面脚本 / Print script](../project/covers13.py)

对照两种画幅的版面和输出规格，按需调整参数并重新出图。

Compare the two layouts and output sizes before adjusting the print settings.

| 16∶9 | 4∶3 |
| :---: | :---: |
| [![16∶9 横版](../covers/IRIS-VII-R13-16x9.jpg)](../covers/IRIS-VII-R13-16x9.jpg) | [![4∶3 窄版](../covers/IRIS-VII-R13-4x3.jpg)](../covers/IRIS-VII-R13-4x3.jpg) |
| 3840 × 2160 PNG · 1920 × 1080 JPEG | 2880 × 2160 PNG · 1440 × 1080 JPEG |

最后一镜 `starpost` 从 F1126 开始。取 F1169（P1160，片内 00:38.667）作静态印版的时间锚。保留燕子朝向、花瓣的铜版线、珠母中的红色四芒星、十二印记、投递邮戳与原来的日英字版。纸底是单独生成的轻纹理。

The last shot starts at F1126. The two layouts use the scene at F1169, not an upscaled video frame. Both call the same drawing routines and retain the bird, iris, pearl, marks, stamp and type plates. A separate stock layer supplies the paper texture.

## 重新出图 / Reprint

在工程目录用 PowerShell 执行。以下命令把原图和预览分别写入不同目录。

Run these PowerShell commands in the project folder to keep the full-size prints and previews in separate folders.

```powershell
$covers = (Get-Item -Path "./project/covers*.py").FullName
python $covers --height 2160 --scale 2 --out ../iris-output/covers/png
python $covers --height 1080 --scale 2 --out ../iris-output/covers/web
```

各次输出同名 PNG。需要同时保留两套时，分别指定不同的 `--out`。高度不超过 1080 时还会输出 JPEG。可指定 `--ratio 16x9` 或 `--ratio 4x3`。显存不足时先试 1080，再降低超采样倍数。

Choose separate output directories with `--out` to keep both sets. At up to 1080 pixels high the printer also exports JPEGs. Use `--ratio 4x3` or `--ratio 16x9` for a single layout. For a smaller GPU, reduce height first, then supersampling.

## 改版 / Layout

修改 `PRINTS` 中的两组参数。绘图板高 1080，横版从 x=0 起算，窄版窗口从 x=240 起算。下表坐标已经换算至各自画幅内。The positions below refer to the visible print window. The compact layout subtracts 240 units from the drawing-board x coordinate.

| 元件 / Group | 16∶9 | 4∶3 |
| --- | ---: | ---: |
| 花心 / Pearl | 960, 516 | 720, 510 |
| 花眼绘制跨度 / Eye span | 1448 | 1252 |
| 印记弧半径 / Arc radii | 622 × 384 | 541 × 335 |
| 邮戳 / Postmark | 176, 161 | 132, 138 |
| 署名 / Credit | 1669, 155 | 1258, 127 |
| 曲名 / Title | 1425, 897 · −6.4° | 990, 911 · −6° |

窄版保住燕尾右端接点，收短左尾，改绘九根刻线，给右下角的标题留一条独立基线。复查 540 高小样、1080 高 JPEG 和 2160 高 PNG。更换署名或字版时先看四个角和最靠近燕子的两枚圆标。

The narrow layout shortens the bird’s trailing line, uses a nine-tick scale and separates the baseline from the lower-left mark. The print program retains all twelve signs. See the [layout guide](../../../skills/design-constructed-collage/guides/cover-reflow.md) for a repeatable check.

## 纸底 / Paper stock

[无字纸底](../project/art/stock.png) 使用 ImageGen 辅助制作。花眼、文字、印章和弧线由封面脚本按两个画幅分别排印。图版散列见[清单](../project/art/sources.json)。

The print script positions the iris, type, stamps and arcs for each format. ImageGen assisted with the blank paper texture. The [manifest](../project/art/sources.json) records the plate hashes.
