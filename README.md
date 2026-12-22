
# Video to ASCII Color CMD Player

<p align="center">
  <img src="ico/5.png" width="140" alt="Video to ASCII Icon">
</p>

<p align="center">
  <a href="https://github.com/yunlilun/Video-to-ASCII/releases/latest">
    <img src="https://img.shields.io/github/v/release/yunlilun/Video-to-ASCII?style=flat-square&color=blue" alt="Release">
  </a>
  <a href="https://github.com/yunlilun/Video-to-ASCII/releases/latest">
    <img src="https://img.shields.io/badge/Download-VideoToASCII.exe-brightgreen?style=flat-square" alt="Download">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="License">
  </a>
  <img src="https://img.shields.io/badge/language-Python%203-blue?style=flat-square" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-Windows-lightgrey?style=flat-square" alt="Windows">
  <img src="https://img.shields.io/badge/i18n-zh__CN%20%7C%20en__US-orange?style=flat-square" alt="i18n">
</p>

**Video to ASCII Color CMD Player** 是一款面向 Windows 平台的视频转终端字符动画工具。项目采用图形化拖放界面（GUI）结合独立命令行播放器（CMD）的双进程架构，将任意常见视频实时解码、流式转换为基于 ANSI 转义序列的彩色 ASCII 字符画面，并提供音画同步、多色彩空间量化、转换耗时估算（ETA）及国际化语言包扩展能力。

- **作者**：bilibili雲鲤制作
- **B站主页**：https://space.bilibili.com/3537124032777001
- **GitHub 仓库**：https://github.com/yunlilun/Video-to-ASCII
- **开源协议**：MIT License
- **当前版本**：v1.0.0
- **最新发行版**：[Releases](https://github.com/yunlilun/Video-to-ASCII/releases/latest)

---

## 界面预览

<p align="center">
  <img src="ico/2.png" width="720" alt="主界面截图">
</p>

<p align="center">
  <img src="ico/3.png" width="720" alt="转换进度截图">
</p>

## CMD 播放效果

<p align="center">
  <img src="ico/4.png" width="720" alt="CMD 播放截图">
</p>

---

## 核心技术特性

### 1. 渲染管线与字符映射
- 基于 OpenCV 逐帧解码视频流，按终端字符约 2:1 的物理宽高比自动修正画面比例，避免纵向拉伸失真。
- 使用亮度加权公式映射高密度 ASCII 字符梯度，保留原视频的明暗层次与轮廓细节。

### 2. 多色彩空间量化引擎
支持 5 种终端色彩输出模式，覆盖从基础等宽文本到高位深色彩计算：
- `单色 (黑白 ASCII)`：纯灰度字符映射，兼容性最高。
- `16 色 (ANSI 16)`：基于欧氏距离匹配标准 ANSI 16 色调色板。
- `256 色 (ANSI 256)`：结合 6×6×6 色立方与 24 级灰阶进行色彩索引量化。
- `24 位真彩色 (RGB 16M)`：通过 ANSI `38;2;R;G;B` 序列输出每字符 24-bit 真彩色。
- `48 位高精度真彩色`：在内部 16-bit/通道空间完成对比度修正与 Bayer 有序抖动后再压缩至终端输出，提升色彩过渡平滑度。

### 3. 流式转换与性能优化
- **流式磁盘缓存**：逐帧转换并直接写入临时二进制缓存文件，不在内存中驻留完整视频帧序列，显著降低内存与显存占用。
- **抽帧控制**：提供 `跟随原视频 / 15 / 24 / 30 / 60 FPS` 帧率上限选项，高帧率视频自动抽帧以匹配命令行控制台刷新率。
- **色彩代码缓存**：播放阶段对量化后的颜色代码建立字典缓存，减少重复字符串拼接开销。

### 4. 独立 CMD 覆盖渲染与音频同步
- 转换完成后自动拉起独立 `cmd.exe` 窗口，启用 Windows 虚拟终端处理（Virtual Terminal Processing）。
- 通过 ANSI 光标定位序列 `\x1b[H` 原地覆盖刷新，隐藏光标并抑制清屏闪烁，实现稳定帧动画输出。
- 优先调用 Windows 原生 MCI 接口播放原视频音轨；若格式不受支持则自动回退至 `ffplay`，不可用时降级为静音画面播放。

### 5. 耗时预估与全量日志
- 实时统计转换进度、处理速度（帧/秒）、已用时间、预计剩余时间（ETA）、预计总耗时及预计播放时长。
- GUI 日志面板与控制台完整输出运行状态，不静默处理，便于排查解码或路径问题。

### 6. 国际化（i18n）与扩展性
- 内置简体中文（`zh_CN`）与英文（`en_US`）界面，支持实时切换。
- 支持加载外部 JSON 自定义语言包，缺失字段自动回退至默认简体中文。
- 自动兼容中文及非 ASCII 文件路径（通过临时 ASCII 映射路径解码）。

---

## 快速开始

### 环境依赖

```bash
pip install opencv-python numpy tkinterdnd2 pillow
```

### 源码运行

```bash
python video_to_ascii.py
```

### 直接使用发行版

前往 [Releases](https://github.com/yunlilun/Video-to-ASCII/releases/latest) 下载 `VideoToASCII.exe`，双击运行后将视频文件拖入窗口即可自动转换并弹出 CMD 播放。

---

## 自定义语言包

支持通过界面“加载语言包”导入外部 `.json` 文件。示例 `ja_JP.json`：

```json
{
  "_code": "ja_JP",
  "_name": "日本語",
  "app_title": "動画をASCIIカラーCMDプレイヤーに変換",
  "drop_hint": "ここに動画をドラッグしてください",
  "btn_choose": "動画を選択",
  "btn_cancel": "キャンセル",
  "status_wait": "動画を待機中..."
}
```

未填写的键名会自动回退到内置简体中文，无需补全全部字段即可生效。

---

## 打包为 EXE

安装打包依赖：

```bash
pip install pyinstaller pillow
```

生成多尺寸 Windows 图标：

```python
from PIL import Image

img = Image.open("256.ico").convert("RGBA")
sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
img.save("app.ico", format="ICO", sizes=sizes)
img.save("icon.png")
```

执行单文件无控制台打包：

```bash
python -m PyInstaller --noconfirm --clean -F -w --name "VideoToASCII" --icon="app.ico" --version-file="version_info.txt" --add-data "app.ico;." --add-data "icon.png;." video_to_ascii.py
```

构建产物位于 `dist/VideoToASCII.exe`。

---

## 目录结构

```text
Video-to-ASCII/
├── ico/
│   ├── 1.png
│   ├── 2.png
│   ├── 3.png
│   ├── 4.png
│   └── 5.png
├── .gitignore
├── LICENSE
├── README.md
└── video_to_ascii.py
```

---

## 贡献与反馈

- 问题追踪与功能建议：请提交至 [Issues](https://github.com/yunlilun/Video-to-ASCII/issues)。
- 欢迎提交 Pull Request 改进色彩量化算法、终端兼容性或语言包。

---

## License

本项目采用 [MIT License](LICENSE) 开源协议。

Copyright (c) 2026 bilibili雲鲤制作
