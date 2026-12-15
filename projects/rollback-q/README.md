# 《rollback/Q》动态设计复刻练习

本页收录非官方的 After Effects 工程、工程素材和使用说明。项目仅供学习交流，不作商业用途。

原作：[rollback/Q](https://www.bilibili.com/video/BV1Wb8p62ErY/)

## 仓库内容

- [下载 collected_v12.zip](https://github.com/novahanser/ai-motion-creation/releases/download/rollback-q-v12/collected_v12.zip) 含第 12 版 AE 工程、配套素材、重建数据与收集报告。
- [长卷拼贴 Skill](../../skills/longscroll-collage-motion/SKILL.md) 提供视口、图层和交接的制作方法。
- [rollback-replica](rollback-replica/README.md)：提供重建脚本与说明。字体索引在本机生成，原片和额外产物不在脚本目录中。

## AE 工程

下载并完整解压 `collected_v12.zip`，在 After Effects 中打开其中的 `rollback_replica_v12.aep`。请保留压缩包内的目录结构；如果在其他电脑上打开时提示缺失素材，可根据提示重新定位到解压后的 `(Footage)` 文件夹。

根据压缩包内的收集报告：

- 工程使用 After Effects 2024，主合成 `RB_MAIN` 为 1920 × 1080、24 fps，时长约 11.33 秒。
- 收集了 516 个素材文件；报告记录收集时缺失素材为 0，使用 AE 自带效果，没有第三方插件或字体依赖。
- 压缩包不包含原片、最终成片、素材重绘的原始生成结果、生成脚本及旧版未使用素材。

以上是原收集报告记录的情况；不同设备打开时请自行检查素材与效果。收集报告和重建 JSON 中包含收集时的本地路径，公开分享前请检查。

## 长卷拼贴 Skill

[longscroll-collage-motion](../../skills/longscroll-collage-motion/SKILL.md) 用来规划横向长卷、视口路径、逐层入场和 AE 工程交付。请按 [Skill 索引](../../skills/README.md)导入，或直接阅读制作步骤。

> 用长卷拼贴的方式安排三个相邻画面，列出视口停靠点、切换方向、各图层的入场次序和需要核对的接缝。

AE 工程可以单独打开。运行 `rollback-replica/` 中的工具还需准备对应环境和文件。使用 After Effects MCP 时请另行准备服务。

## 权利与 AI 使用说明

本次复刻使用 AI逐帧拆解、测量、After Effects 工程搭建及渲染流程由 Claude完成；部分图像素材使用imagegen生成，参考原片画面重新绘制，并非直接取自原片。

---

[项目目录](../README.md) · [下载中心](../../downloads/README.md) · [Projects](../README.en.md) · [Downloads](../../downloads/README.en.md)
