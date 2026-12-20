# Skill 索引

**简体中文** · [English](README.en.md)　｜　[首页](../README.md) · [项目](../projects/README.md) · **Skill** · [下载](../downloads/README.md)

每份 Skill 均可单独安装。点击名称阅读说明，按任务和预期交付选择下载包。

《Cyaegha》的制作经验已补入音乐分镜、图形动效、平面拼贴和 AE 制作四份指南。规划揭示与分层可用 `pv-reveal-and-layering`。

## 按任务选择

### 平面设计

| Skill | 用途 | 典型交付 | 下载 |
| --- | --- | --- | --- |
| [design-visual-tension](design-visual-tension/SKILL.md) | 为海报、封面和广告主视觉选色与构图，检查阅读顺序、视觉重心和字号层级。 | 配色方案、31 组对照练习与可编辑 SVG | [ZIP](../downloads/skills/design-visual-tension.zip?raw=true) |
| [design-chrome-cobalt-light-core](design-chrome-cobalt-light-core/SKILL.md) | 用中性铬、钴蓝和白色光核设计主视觉与材质分层。 | 主视觉、材质与光照分层方案 | [ZIP](../downloads/skills/chrome-light-core.zip?raw=true) |
| [design-constructed-collage](design-constructed-collage/SKILL.md) | 组织主体、剪影与负形，为不同画幅重排海报和封面。 | 静态版面、多比例成图与分层稿 | [ZIP](../downloads/skills/design-constructed-collage.zip?raw=true) |

使用 [平面设计包](../downloads/skills/design-visual-tension.zip?raw=true) 时，解压后打开 `assets/atlas.html`，即可离线阅读讲解、查看实作图、并排比较两版设计。课堂截图由你在本地载入，可按课程选择视频自动取帧，也可逐张选择图片。刷新或关闭网页后清除。

### 动效设计与制作

| Skill | 用途 | 典型交付 | 下载 |
| --- | --- | --- | --- |
| [motion-design-judgment](motion-design-judgment/SKILL.md) | 审看成片或比较版本，按画面区域和帧区间列出修改优先级。 | 带帧号的审片意见与验证方法 | [.skill](../downloads/skills/motion-design-judgment.skill?raw=true) |
| [longscroll-collage-motion](longscroll-collage-motion/SKILL.md) | 规划横向长卷的版面、视口停靠点和跨屏衔接。 | 长卷缩图、视口表与接缝检查 | [.skill](../downloads/skills/longscroll-collage-motion.skill?raw=true) |
| [ae-motion-craft](ae-motion-craft/SKILL.md) | 在 After Effects 搭建可编辑工程，接入 Blender 分层并验证交付。 | 可编辑合成、渲染检查与工程收集 | [.skill](../downloads/skills/ae-motion-craft.skill?raw=true) |
| [compose-graphic-motion](compose-graphic-motion/SKILL.md) | 为既定镜头编排图层关键帧、读数停留、遮罩和局部转场。 | 图层动作表、关键帧与局部预览 | [ZIP](../downloads/skills/compose-graphic-motion.zip?raw=true) |
| [direct-rhythm-pv](direct-rhythm-pv/SKILL.md) | 按音乐段落安排分镜、景别、相机运动和镜头间的速度衔接。 | 分镜表、音乐切点与运镜方案 | [ZIP](../downloads/skills/direct-rhythm-pv.zip?raw=true) |
| [ice-motion-design](ice-motion-design/SKILL.md) | 调整字组与固定横窗内的运动，叠加渐进霜纹并导出 AE 轨迹。 | 逐帧 CSV、AE 空对象与五套 LUT | [ZIP](../downloads/skills/ice-motion-design.zip?raw=true) |
| [pv-reveal-and-layering](pv-reveal-and-layering/SKILL.md) | 从故事与音乐确定揭示顺序，组织渲染层、快切与首尾循环。 | 揭示顺序、分层方案和循环检查 | [ZIP](../downloads/skills/pv-reveal-and-layering.zip?raw=true) |

如果分镜和相机轨迹已经确定，用 `compose-graphic-motion` 调整图层。需要按音乐重排镜头时选 `direct-rhythm-pv`。只需比较成片时选 `motion-design-judgment`。需要现成的运动曲线、霜纹或调色表时选 `ice-motion-design`。

同时需要平面拼贴、图形动效和音乐分镜时，可下载《magical, very magical world》的[三份制作 Skill 合集](https://github.com/novahanser/ai-motion-creation/releases/download/iris-vii-r13/IRIS-VII-R13-Skills.zip)。独立包和合集保留各自发布时的说明。

## 安装与使用

1. 下载所选文件。`.skill` 也是 ZIP 格式，支持该格式的工具可直接导入。
2. 按目录安装时，解压后将完整的同名目录放进工具的技能目录。确认 `SKILL.md` 直接位于该目录内，保留随附的指南、脚本和界面配置。
3. 按名称调用。阅读设计说明无需安装其他软件。运行脚本时按相应指南准备依赖，在所选 Skill 目录执行命令。

[核对十个下载包的 SHA-256](../downloads/skills/SHA256SUMS.txt)。

## 使用许可

原创作品、文档和 Skill 说明采用 CC BY-NC 4.0，原创代码采用 PolyForm Noncommercial 1.0.0。**商业或盈利用途须另行取得授权。** 署名要求和第三方素材的适用范围见[许可说明](../LICENSE.md)。
