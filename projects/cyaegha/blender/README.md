# Cyaegha · 三组 Blender 场景

用保留下来的生成脚本重建了三份可编辑工程。直接打开下表中的文件即可查看网格、材质和带关键帧的相机，无需运行脚本或安装插件。Layout 默认进入相机视图，按小键盘 0 可切换视角，在视图右上角可切换叠加显示。

| 工程 | 生成脚本 | 网格对象 | 相机 | 帧范围 | 建议查看的帧 |
| --- | --- | ---: | ---: | --- | --- |
| [Arcades](art/loom/Arcades.blend) | [arcades.py](src/arcades.py) | 162 | 3 | 1–768 | 1、193、481，切换三组建筑空间 |
| [Folium](art/Folium.blend) | [folium.py](src/folium.py) | 196 | 10 | 1–900 | 373 进入花部特写，625 返回通道 |
| [Gate](art/court/Gate.blend) | [portico.py](src/portico.py) | 220 | 2 | 1–247 | 116 查看门廊，145 切换相机 |

这些场景使用 1920 × 1080、60 fps 和 Workbench 材质色预览。随附的 .npy 文件存放相机参数，打开工程时无需加载。场景不含成片的外部着色、后期合成或音轨，也无法确认与当时手动保存的版本完全一致。

## 从脚本重建

将整个 `src` 目录复制到一个空目录中，在该空目录打开终端。需要能从命令行运行 Blender 5.2，使用其自带的 Python 和 NumPy。三条命令相互独立，可按需运行。

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python src/arcades.py
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python src/folium.py
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python src/portico.py
```

**请使用独立后台进程。** 脚本会重置当前场景，并覆盖同级 `art` 目录中同名的输出文件。另两份脚本会导入 `folium.py`，请保留三份脚本的相对位置。发布副本清除了工作区中的本机路径，设置了起始视图，并将额外的网格缓存改为按需导出。如需导出顶点、索引和分块数据，在所选命令末尾追加 `-- --mesh-buffers`。

## 验证范围

使用 Blender 5.2.5 LTS 分别生成并重新打开了三份工程。检查了网格属性、相机和焦距动画、首尾帧以及全部切镜帧，未发现外链依赖。未逐帧渲染，也未测试可选的网格缓存导出。
