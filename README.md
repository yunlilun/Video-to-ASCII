```markdown
# Video to ASCII Color CMD Player

<p align="center">
  <img src="ICO/5.png" width="140" alt="Video to ASCII Icon">
</p>

<p align="center">
  <a href="https://github.com/yunlilun/Video-to-ASCII/releases">
    <img src="https://img.shields.io/github/v/release/yunlilun/Video-to-ASCII?style=flat-square&color=blue" alt="Release">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="License">
  </a>
  <img src="https://img.shields.io/badge/language-Python%203-blue?style=flat-square" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-Windows-lightgrey?style=flat-square" alt="Windows">
</p>

视频转 ASCII 彩色命令行播放器。支持 GUI 拖放视频、选择字符分辨率、多种终端色彩模式、帧率限制、转换耗时与 ETA 计算，转换完成后自动弹出独立 CMD 窗口播放，并支持同步播放原视频声音。

- 作者：bilibili雲鲤制作
- B站主页：https://space.bilibili.com/3537124032777001
- GitHub：https://github.com/yunlilun/Video-to-ASCII
- 协议：MIT License
- 版本：1.0.0

## 界面预览

<p align="center">
  <img src="ICO/2.png" width="720" alt="主界面截图">
</p>

<p align="center">
  <img src="ICO/3.png" width="720" alt="转换进度截图">
</p>

## CMD 播放效果

<p align="center">
  <img src="ICO/4.png" width="720" alt="CMD 播放截图">
</p>

## 功能特性

- 支持拖入或选择任意常见视频文件：mp4 / avi / mkv / mov / wmv / flv / webm / m4v / ts
- 自动处理中文及非 ASCII 路径
- 字符分辨率可选：40 / 60 / 80 / 100 / 120 / 160 列或自定义列数
- 支持 5 种色彩模式：
  - 单色（黑白 ASCII）
  - 16 色（ANSI 16）
  - 256 色（ANSI 256）
  - 24 位真彩色（RGB 16M）
  - 48 位高精度真彩色（16bit/通道计算 + Bayer 抖动输出）
- 播放帧率上限可选：跟随原视频 / 15 / 24 / 30 / 60 FPS
- 实时显示转换进度、已用时间、转换速度、预计剩余时间、预计总耗时、预计播放时长
- 流式写入临时缓存文件，不在内存中积攒整个视频
- 转换完成后自动启动新的 CMD 窗口，使用 ANSI 转义序列覆盖刷新播放
- 支持同步播放声音：优先 Windows MCI，失败时尝试 ffplay，不可用时仅播放画面
- 支持中英文界面切换，支持加载外部 JSON 自定义语言包
- 完整运行日志输出，不静默处理
- 主窗口标题包含作者、B站主页、MIT 协议和 GitHub 地址

## 环境依赖

```bash
pip install opencv-python numpy tkinterdnd2 pillow
```

## 源码运行

```bash
python video_to_ascii.py
```

## 自定义语言包

支持加载外部 `.json` 语言文件。示例 `ja_JP.json`：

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

未填写的字段会自动回退到内置简体中文。

## 打包为 EXE

安装打包工具：

```bash
pip install pyinstaller pillow
```

生成多尺寸图标：

```python
from PIL import Image

img = Image.open("256.ico").convert("RGBA")
sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
img.save("app.ico", format="ICO", sizes=sizes)
img.save("icon.png")
```

执行打包命令：

```bash
python -m PyInstaller --noconfirm --clean -F -w --name "VideoToASCII" --icon="app.ico" --version-file="version_info.txt" --add-data "app.ico;." --add-data "icon.png;." video_to_ascii.py
```

生成文件位于 `dist/VideoToASCII.exe`。

## 目录结构

```text
Video-to-ASCII/
├── ICO/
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

## License

MIT License © 2026 bilibili雲鲤制作
```
