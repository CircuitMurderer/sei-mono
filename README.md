# Sei Mono

Sei Mono 是面向终端和代码编辑器的中英等宽字体，支持代码连字、单格 Nerd Fonts 图标和等距盲文点阵。汉字占两格，拉丁字母占一格。1.0.0 提供 Regular、Bold、Italic 和 Bold Italic 四款 TrueType 字体。

![Sei Mono 样张：中英文代码、连写图标和等距盲文点阵](specimen.png)

## 下载与安装

在 [1.0.0 发布页](https://github.com/CircuitMurderer/sei-mono/releases/tag/v1.0.0) 下载 `SeiMono-1.0.0.zip` 并解压。

- **macOS**：用「字体册」打开四个 TTF 并安装。
- **Windows**：选中四个 TTF，右键选择「安装」。
- **Linux**：把 TTF 放进 `~/.local/share/fonts/SeiMono/`，然后运行 `fc-cache -f`。

在应用的字体设置里选择 **Sei Mono**。iTerm2 的路径是 Settings → Profiles → Text → Font。若打开了独立的非 ASCII 字体，请也把它设为 Sei Mono。部分终端会自行绘制盲文和 Powerline 字符，实际点阵也取决于终端的行距。

## 字形来源

| 部分 | 来源与处理 |
| --- | --- |
| 拉丁字形与代码连字 | [OpenMono 1.002](https://github.com/anomalyco/openmono/tree/v1.002)，由 Anomaly 基于 [Iosevka](https://github.com/be5invis/Iosevka) 制作 |
| 常规、斜体的中文 | [霞鹜文楷屏幕阅读版等宽 GB 1.521](https://github.com/lxgw/LxgwWenKai-Screen/releases/tag/v1.521)，取自 [JetBrainsLxgwNerdMono 1.3](https://github.com/lvbibir/JetBrainsLxgwNerdMono/tree/v1.3) |
| 粗体、粗斜体的中文 | [霞鹜臻楷 GB](https://github.com/lxgw/LxgwZhenKai)，取自同一 JetBrainsLxgwNerdMono 发布版 |
| 图标 | [Maple Mono NF CN 7.900](https://github.com/subframe7536/maple-font/releases/tag/v7.9) 提供 10,379 个 Nerd Fonts 3.4.0 图标码位。另有 17 个图标取自 JetBrainsLxgwNerdMono。图标轮廓缩进一格，Powerline 分隔符沿字格边缘对齐 |
| 补充符号 | [Ioskeley Mono Nerd Font](https://github.com/ahatem/IoskeleyMono/releases/tag/2025.09.19-4)，共补齐 687 个。包括直接映射的齿轮 `⚙`，以及从 Font Awesome 图标映射的 `☾`、`✎` |
| 盲文 | Sei Mono 自制，覆盖 U+2800–U+28FF。每格是 2 × 4 个圆角方点，跨格点距保持一致。点宽为横向点距的 60% |

## 许可证

**Sei Mono 字体采用 [SIL Open Font License 1.1](OFL.txt)。** 可以用于个人和商业项目，也可以修改、嵌入和再分发。分发字库时请随附版权和许可证，遵守 OFL 的保留名称条款与单独销售限制。

各上游字体、Nerd Fonts 图标集及其许可详见 [第三方声明](THIRD-PARTY-NOTICES.md)。发行 ZIP 同样附带所有声明和许可原文。

## 修改字形

[fonts/](fonts/) 中的 TTF 包含 TrueType 轮廓、字宽和 OpenType 布局表。可以用 FontForge 等编辑器打开，也可以用 [FontTools TTX](https://fonttools.readthedocs.io/en/latest/ttx.html) 导出并重编译。发布修改版时请更新字体名称和版本，并附上许可与版权声明。

[盲文字形生成脚本](tools/regenerate-braille.py) 记录了原始点阵几何。安装 `fonttools` 后可用下列命令从任一款随附字体重新生成其盲文字形。

```sh
python3 tools/regenerate-braille.py fonts/SeiMono-Regular.ttf SeiMono-Regular-regenerated.ttf
```
