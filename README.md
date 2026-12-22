# Video to ASCII Color CMD Player

视频转 ASCII 彩色命令行播放器。支持 GUI 拖放视频、选择字符分辨率、多种终端色彩模式、帧率限制、转换耗时与 ETA 计算，转换完成后自动弹出独立 CMD 窗口播放，并支持同步播放原视频声音。

- 作者：bilibili雲鲤制作
- B站主页：https://space.bilibili.com/3537124032777001
- GitHub：https://github.com/yunlilun/Video-to-ASCII
- 协议：MIT License
- 版本：1.0.0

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

## 环境依赖

```bash
pip install opencv-python numpy tkinterdnd2 pillow
