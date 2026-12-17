# Rush · 制作源码存档

这里收录能从制作记录中恢复的 Python 和 GLSL 源文件。路径按原工程的用途整理，部分散落的文件合并到同一个目录。多次迭代保留了不同阶段的镜头，部分原脚本由当时分次写入的代码重新拼接。请先阅读所需模块，在空白副本中试验。

| 目录 | 建议入口 | 内容 |
| --- | --- | --- |
| Tools | [score.py](Tools/score.py)、[cut03.py](Tools/cut03.py)、[plates.py](Tools/plates.py) | 开场时钟、倒数 A 版缩放、印刷分层与画面调度 |
| Segments/Beats | [segments.txt](Segments/Beats/segments.txt)、[cues.txt](Segments/Beats/cues.txt) | 段落、切点与人声原始记录。AE 可直接使用包内已装配的标记脚本。 |
| Segments/02 | [refrain.py](Segments/02/Project/Source/refrain.py) | 四声人声的折页切换和透视 |
| Segments/03 | [folio.py](Segments/03/Project/Source/folio.py) | 卡片、画册、扇面和角色的遮罩关系 |
| R2/Lib | [hortus_stage.py](R2/Lib/hortus_stage.py) | 花廊几何与相机路径 |
| Segments/04 | [afterprint.py](Segments/04/Project/Source/afterprint.py)、[binding.py](Segments/04/Project/Source/binding.py) | 末段图形转场与唱片回收 |
| Passes | [loom.py](Passes/loom.py)、[panes.glsl](Passes/panes.glsl)、[selenite.glsl](Passes/selenite.glsl) | 通道、拼版、星轨等镜头的程序与着色片段 |
| Cache/Full/src | [timeline.json](Cache/Full/src/timeline.json)、[snap.py](Cache/Full/src/snap.py)、[screen120.py](Cache/Full/src/screen120.py) | 原 1440p120 剪辑表、红廊转向和合成采样。此目录只保留源码。 |

## 运行边界

- Blender 与 AE 的入口见上级目录。它们与这里的渲染管线可以分开使用。
- 旧管线用 Python、NumPy、OpenCV、Pillow、ModernGL、FFmpeg 和 FFprobe。若干场景还需要当时的动态导入模块、原始图层、纹理图集、镜头数据与几何缓存。部分版本的 horizon、keys2、sundive、v3lamp、zenith 等依赖未能恢复。GLSL 文件中有共享头、独立阶段和被其他程序拼接的片段。
- 剪辑表每行依次是镜头名、起帧、结束帧、源版本、采样数。历史路径指向原先的本地分段和音乐，压缩包没有附带这些媒体。旧流程可能写出中间文件，需要单独的工作目录。
- 整理时将本机路径改为相对路径或字体文件名，FFmpeg 输出参数改为遇到同名文件即停止。Python 源码已做语法解析。未跑完整图形管线。
