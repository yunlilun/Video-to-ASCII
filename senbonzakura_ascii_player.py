# -*- coding: utf-8 -*-
# 作者: bilibili雲鲤制作
# B站主页: https://space.bilibili.com/3537124032777001
# 协议: MIT License
# GitHub: https://github.com/yunlilun/Video-to-ASCII
# 版本: 1.0.0
# 说明: 视频转 ASCII 彩色命令行播放器

import os
import sys
import json
import time
import math
import shutil
import ctypes
import tempfile
import threading
import subprocess
import cv2
import numpy as np
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
from tkinterdnd2 import DND_FILES, TkinterDnD

# 全局配置
APP_VERSION = "1.0.0"
AUTHOR_NAME = "bilibili雲鲤制作"
BILIBILI_URL = "https://space.bilibili.com/3537124032777001"
GITHUB_URL = "https://github.com/yunlilun/Video-to-ASCII"
LICENSE_NAME = "MIT协议"
CODE_WATERMARK = f"{AUTHOR_NAME} | {BILIBILI_URL} | {LICENSE_NAME} | {GITHUB_URL}"

ASCII_CHARS = np.array(list(" .:-=+*#%@"))

ANSI16_RGB = np.array([
    [0, 0, 0], [128, 0, 0], [0, 128, 0], [128, 128, 0],
    [0, 0, 128], [128, 0, 128], [0, 128, 128], [192, 192, 192],
    [128, 128, 128], [255, 0, 0], [0, 255, 0], [255, 255, 0],
    [0, 0, 255], [255, 0, 255], [0, 255, 255], [255, 255, 255]
], dtype=np.float32)

WIDTH_KEYS = ["40", "60", "80", "100", "120", "160", "custom"]
COLOR_KEYS = ["mono", "ansi16", "ansi256", "truecolor24", "truecolor48"]
FPS_KEYS = ["follow", "15", "24", "30", "60"]

# 内置语言包
BUILTIN_LANG_PACKS = {
    "zh_CN": {
        "_name": "简体中文",
        "app_title": "视频转 ASCII 彩色命令行播放器",
        "drop_hint": "将任意视频拖到此处\n(支持 mp4 / avi / mkv / mov / wmv / flv / webm 等)",
        "btn_choose": "选择视频文件",
        "btn_cancel": "取消转换",
        "btn_load_lang": "加载语言包",
        "lbl_lang": "界面语言:",
        "opt_frame": "渲染与色彩设置",
        "lbl_width": "字符分辨率(列宽):",
        "lbl_custom_width": "列 (自定义可填)",
        "width_custom": "自定义",
        "width_levels": ["低", "中低", "标准", "高", "超高", "极致"],
        "lbl_color": "色彩模式:",
        "color_mono": "单色 (黑白 ASCII)",
        "color_ansi16": "16色 (ANSI 16)",
        "color_ansi256": "256色 (ANSI 256)",
        "color_truecolor24": "24位真彩色 (RGB 16M)",
        "color_truecolor48": "48位高精度真彩色 (16bit/通道计算)",
        "lbl_fps": "播放帧率上限:",
        "fps_follow": "跟随原视频 (自动)",
        "chk_audio": "CMD播放时同步播放声音",
        "prog_frame": "进度与耗时计算",
        "status_wait": "等待拖入视频...",
        "status_prepare": "准备转换...",
        "eta_init": "已用时间: --:-- | 预计剩余: --:-- | 预计总耗时: --:-- | 预计播放时长: --:--",
        "eta_fmt": "已用时间: {elapsed} | 预计剩余: {eta} | 预计总耗时: {total} | 预计播放时长: {play}",
        "log_frame": "程序运行日志（全部打印）",
        "log_started": "[INFO] 程序已启动，可将任意视频拖入上方区域。",
        "log_busy": "[WARN] 当前正在处理视频，请等待完成或点击取消。",
        "log_no_file": "[ERROR] 文件不存在: {path}",
        "log_cancel_req": "[WARN] 正在请求取消转换...",
        "log_received": "收到视频: {path}",
        "log_non_ascii": "[INFO] 检测到非ASCII路径，复制到临时ASCII路径以兼容解码: {path}",
        "log_open_fail": "[ERROR] 无法打开视频文件（解码器不支持或文件损坏）。",
        "log_video_info": "视频信息: {w}x{h}, 原帧率={fps:.2f} FPS, 总帧数={frames}",
        "log_config": "转换配置: 字符尺寸={w}x{h}, 色彩={color}, 抽帧步长={step}, 播放帧率={fps:.2f} FPS",
        "log_audio": "音频同步: {state}",
        "state_on": "开启",
        "state_off": "关闭",
        "log_est_size": "预计缓存大小: {mb:.2f} MB",
        "log_progress": "{status} | 已用 {elapsed} | 剩余约 {eta}",
        "status_converting": "转换中: 已处理 {cur}/{total} 帧 ({pct:.1f}%), 速度 {speed:.1f} 帧/秒",
        "log_canceled": "[WARN] 用户取消了转换。",
        "log_aborted": "[INFO] 转换已中止，临时缓存已清理。",
        "log_convert_err": "[ERROR] 转换异常: {err}",
        "log_convert_done": "转换完成: 共 {frames} 帧, 耗时 {elapsed}, 缓存大小 {mb:.2f} MB",
        "log_play_dur": "实际播放时长预计: {dur}",
        "status_done_launch": "转换完成，正在启动 CMD 窗口播放 (预计 {dur})...",
        "log_launching": "[INFO] 正在启动新的 CMD 窗口播放...",
        "log_cmd_pid": "[INFO] CMD 播放进程已启动，PID: {pid}",
        "log_ready_next": "[INFO] 可继续拖入下一个视频。",
        "err_title": "错误",
        "err_msg": "处理失败，详情请看日志。",
        "lang_loaded": "[INFO] 已加载自定义语言包: {name} ({code})",
        "lang_load_fail": "[ERROR] 加载语言包失败: {err}",
        "lang_dialog_title": "选择 JSON 语言包文件",
        "cmd_title_prefix": "ASCII 播放器",
        "cmd_no_meta": "找不到元数据文件",
        "cmd_playing": "[INFO] 开始播放: {path}",
        "cmd_mode_info": "[INFO] 模式: {mode}, 尺寸: {w}x{h}, 帧率: {fps:.2f} FPS, 总帧数: {total}",
        "cmd_est_dur": "[INFO] 预计画面时长: {dur}",
        "cmd_ctrl_c": "[INFO] 按 Ctrl+C 可提前退出...",
        "cmd_interrupted": "\n[INFO] 用户中断播放",
        "cmd_finished": "[INFO] 播放结束，共播放 {frames} 帧",
        "cmd_press_enter": "按回车键关闭此窗口...",
        "audio_started": "[音频] MCI 已启动同步声音播放: {name}",
        "audio_ffplay": "[音频] 使用 ffplay 播放声音",
        "audio_none": "[音频] 当前环境无法播放声音，仅播放画面",
        "audio_skip": "[音频] 未找到媒体文件，跳过声音播放",
    },
    "en_US": {
        "_name": "English",
        "app_title": "Video to ASCII Color CMD Player",
        "drop_hint": "Drag and drop any video here\n(Supports mp4 / avi / mkv / mov / wmv / flv / webm, etc.)",
        "btn_choose": "Choose Video",
        "btn_cancel": "Cancel",
        "btn_load_lang": "Load Language Pack",
        "lbl_lang": "Language:",
        "opt_frame": "Render & Color Settings",
        "lbl_width": "Char Width (cols):",
        "lbl_custom_width": "cols (custom editable)",
        "width_custom": "Custom",
        "width_levels": ["Low", "Med-Low", "Standard", "High", "Ultra", "Extreme"],
        "lbl_color": "Color Mode:",
        "color_mono": "Monochrome (B&W ASCII)",
        "color_ansi16": "16 Colors (ANSI 16)",
        "color_ansi256": "256 Colors (ANSI 256)",
        "color_truecolor24": "24-bit TrueColor (RGB 16M)",
        "color_truecolor48": "48-bit High Precision TrueColor (16bit/ch)",
        "lbl_fps": "Max Playback FPS:",
        "fps_follow": "Follow Original (Auto)",
        "chk_audio": "Play synchronized audio in CMD",
        "prog_frame": "Progress & Time Estimation",
        "status_wait": "Waiting for video...",
        "status_prepare": "Preparing...",
        "eta_init": "Elapsed: --:-- | ETA: --:-- | Est. Total: --:-- | Play Duration: --:--",
        "eta_fmt": "Elapsed: {elapsed} | ETA: {eta} | Est. Total: {total} | Play Duration: {play}",
        "log_frame": "Run Log (Full Output)",
        "log_started": "[INFO] Application started. Drop a video above.",
        "log_busy": "[WARN] Busy processing video. Please wait or cancel.",
        "log_no_file": "[ERROR] File does not exist: {path}",
        "log_cancel_req": "[WARN] Requesting cancellation...",
        "log_received": "Received video: {path}",
        "log_non_ascii": "[INFO] Non-ASCII path detected, copying to temp ASCII path: {path}",
        "log_open_fail": "[ERROR] Cannot open video (unsupported codec or corrupted).",
        "log_video_info": "Video Info: {w}x{h}, Raw FPS={fps:.2f}, Total Frames={frames}",
        "log_config": "Config: Char Size={w}x{h}, Color={color}, Step={step}, Play FPS={fps:.2f}",
        "log_audio": "Audio Sync: {state}",
        "state_on": "ON",
        "state_off": "OFF",
        "log_est_size": "Estimated cache size: {mb:.2f} MB",
        "log_progress": "{status} | Elapsed {elapsed} | ETA {eta}",
        "status_converting": "Converting: {cur}/{total} frames ({pct:.1f}%), {speed:.1f} fps",
        "log_canceled": "[WARN] Conversion canceled by user.",
        "log_aborted": "[INFO] Conversion aborted, temp cache cleaned.",
        "log_convert_err": "[ERROR] Conversion error: {err}",
        "log_convert_done": "Conversion done: {frames} frames, elapsed {elapsed}, cache {mb:.2f} MB",
        "log_play_dur": "Estimated playback duration: {dur}",
        "status_done_launch": "Done. Launching CMD player (est. {dur})...",
        "log_launching": "[INFO] Launching new CMD window...",
        "log_cmd_pid": "[INFO] CMD player started, PID: {pid}",
        "log_ready_next": "[INFO] Ready for next video.",
        "err_title": "Error",
        "err_msg": "Processing failed. Check log for details.",
        "lang_loaded": "[INFO] Loaded custom language pack: {name} ({code})",
        "lang_load_fail": "[ERROR] Failed to load language pack: {err}",
        "lang_dialog_title": "Select JSON Language Pack",
        "cmd_title_prefix": "ASCII Player",
        "cmd_no_meta": "Metadata file not found",
        "cmd_playing": "[INFO] Playing: {path}",
        "cmd_mode_info": "[INFO] Mode: {mode}, Size: {w}x{h}, FPS: {fps:.2f}, Frames: {total}",
        "cmd_est_dur": "[INFO] Estimated duration: {dur}",
        "cmd_ctrl_c": "[INFO] Press Ctrl+C to exit early...",
        "cmd_interrupted": "\n[INFO] Interrupted by user",
        "cmd_finished": "[INFO] Playback finished, {frames} frames played",
        "cmd_press_enter": "Press Enter to close this window...",
        "audio_started": "[Audio] MCI started synchronized audio: {name}",
        "audio_ffplay": "[Audio] Playing audio with ffplay",
        "audio_none": "[Audio] No audio backend available, video only",
        "audio_skip": "[Audio] Media file not found, skipping audio",
    }
}


class I18nManager:
    def __init__(self):
        self.packs = {k: dict(v) for k, v in BUILTIN_LANG_PACKS.items()}
        self.current_code = "zh_CN"

    def t(self, key, **kwargs):
        pack = self.packs.get(self.current_code, {})
        default = self.packs.get("zh_CN", {})
        val = pack.get(key, default.get(key, key))
        if kwargs and isinstance(val, str):
            try:
                return val.format(**kwargs)
            except Exception:
                return val
        return val

    def load_external_pack(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        if not isinstance(data, dict):
            raise ValueError("Language pack must be a JSON object")
        code = data.get("_code") or os.path.splitext(os.path.basename(path))[0]
        data["_code"] = code
        if "_name" not in data:
            data["_name"] = code
        merged = dict(BUILTIN_LANG_PACKS["zh_CN"])
        merged.update(data)
        self.packs[code] = merged
        return code, merged["_name"]


I18N = I18nManager()


def format_time(sec):
    if sec is None or sec < 0 or math.isnan(sec) or math.isinf(sec):
        return "--:--"
    sec = int(round(sec))
    m, s = divmod(sec, 60)
    h, m = divmod(m, 60)
    if h > 0:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def enable_windows_ansi():
    if os.name == 'nt':
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)
        mode = ctypes.c_uint32()
        if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            mode.value |= 0x0004
            kernel32.SetConsoleMode(handle, mode)


def ensure_console_attached():
    if os.name == 'nt' and (sys.stdout is None or not sys.stdout.isatty()):
        try:
            ctypes.windll.kernel32.AttachConsole(-1)
            sys.stdout = open("CONOUT$", "w", encoding="utf-8", buffering=1)
            sys.stderr = open("CONOUT$", "w", encoding="utf-8", buffering=1)
            sys.stdin = open("CONIN$", "r", encoding="utf-8")
        except Exception:
            pass


def get_resource_path(filename):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, filename)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)


def set_app_icon(root):
    for name in ("icon.png", "icon.gif", "icon_src.png"):
        path = get_resource_path(name)
        if os.path.exists(path):
            try:
                img = tk.PhotoImage(file=path)
                root.iconphoto(True, img)
                root._icon_img = img
                return
            except Exception:
                pass
    for name in ("app.ico", "icon.ico"):
        path = get_resource_path(name)
        if os.path.exists(path) and os.name == "nt":
            try:
                root.iconbitmap(path)
                return
            except Exception:
                pass


# 音频播放
class AudioPlayer:
    def __init__(self, media_path, t_func):
        self.media_path = media_path
        self.t = t_func
        self.alias = f"ascii_audio_{int(time.time() * 1000)}"
        self.started = False
        self.proc = None
        self.mode = None

    def start(self):
        if not self.media_path or not os.path.exists(self.media_path):
            print(self.t("audio_skip"), flush=True)
            return

        if os.name == 'nt':
            try:
                winmm = ctypes.windll.winmm
                cmd_open = f'open "{self.media_path}" alias {self.alias}'
                ret = winmm.mciSendStringW(cmd_open, None, 0, None)
                if ret != 0:
                    cmd_open = f'open "{self.media_path}" type mpegvideo alias {self.alias}'
                    ret = winmm.mciSendStringW(cmd_open, None, 0, None)
                if ret == 0:
                    ret_play = winmm.mciSendStringW(f'play {self.alias}', None, 0, None)
                    if ret_play == 0:
                        self.started = True
                        self.mode = "MCI"
                        print(self.t("audio_started", name=os.path.basename(self.media_path)), flush=True)
                        return
                    winmm.mciSendStringW(f'close {self.alias}', None, 0, None)
                else:
                    winmm.mciSendStringW(f'close {self.alias}', None, 0, None)
            except Exception:
                pass

        ffplay = shutil.which("ffplay")
        if ffplay:
            try:
                self.proc = subprocess.Popen(
                    [ffplay, "-nodisp", "-autoexit", "-loglevel", "quiet", self.media_path],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
                )
                self.started = True
                self.mode = "ffplay"
                print(self.t("audio_ffplay"), flush=True)
                return
            except Exception:
                pass

        print(self.t("audio_none"), flush=True)

    def stop(self):
        if not self.started:
            return
        try:
            if self.mode == "MCI" and os.name == 'nt':
                winmm = ctypes.windll.winmm
                winmm.mciSendStringW(f'stop {self.alias}', None, 0, None)
                winmm.mciSendStringW(f'close {self.alias}', None, 0, None)
            elif self.mode == "ffplay" and self.proc:
                self.proc.terminate()
        except Exception:
            pass
        self.started = False


# CMD 播放模式
def play_in_cmd(meta_file, cache_file):
    ensure_console_attached()

    if not os.path.exists(meta_file):
        print("Metadata file not found")
        input("Press Enter...")
        return

    with open(meta_file, 'r', encoding='utf-8') as f:
        meta = json.load(f)

    cmd_pack = meta.get("cmd_strings") or BUILTIN_LANG_PACKS["zh_CN"]

    def ct(key, **kw):
        val = cmd_pack.get(key, BUILTIN_LANG_PACKS["zh_CN"].get(key, key))
        try:
            return val.format(**kw) if kw else val
        except Exception:
            return val

    width = meta['width']
    height = meta['height']
    fps = meta['fps']
    color_key = meta['color_key']
    video_path = meta['video_path']
    play_audio = meta['play_audio']
    total_frames = meta['written_frames']
    frame_bytes = meta['frame_bytes']

    if os.name == 'nt':
        cols = max(40, min(220, width + 4))
        lines = max(15, min(120, height + 4))
        os.system(f"mode con cols={cols} lines={lines}")
        os.system("chcp 65001 >nul")
        title_base = ct("cmd_title_prefix")
        os.system(f'title {title_base} - {os.path.basename(video_path)}')
        enable_windows_ansi()

    print(ct("cmd_playing", path=video_path), flush=True)
    mode_display = I18N.packs.get(meta.get("lang_code", "zh_CN"), {}).get(f"color_{color_key}", color_key)
    print(ct("cmd_mode_info", mode=mode_display, w=width, h=height, fps=fps, total=total_frames), flush=True)
    print(ct("cmd_est_dur", dur=format_time(total_frames / max(fps, 0.1))), flush=True)
    print(ct("cmd_ctrl_c"), flush=True)

    audio = None
    if play_audio:
        audio = AudioPlayer(video_path, ct)
        audio.start()

    color_cache = {}

    def get_color_code(val):
        code = color_cache.get(val)
        if code is None:
            if color_key == "ansi16":
                code = f"\x1b[{30 + val if val < 8 else 82 + val}m"
            elif color_key == "ansi256":
                code = f"\x1b[38;5;{val}m"
            elif color_key in ("truecolor24", "truecolor48"):
                r, g, b = val
                code = f"\x1b[38;2;{r};{g};{b}m"
            else:
                code = ""
            color_cache[val] = code
        return code

    sys.stdout.write("\x1b[?25l\x1b[2J\x1b[H")
    sys.stdout.flush()

    frame_delay = 1.0 / max(fps, 0.1)
    frame_index = 0

    try:
        with open(cache_file, 'rb') as f:
            start_time = time.perf_counter()
            while True:
                raw = f.read(frame_bytes)
                if len(raw) < frame_bytes:
                    break

                lines_out = []

                if color_key == "mono":
                    idx_map = np.frombuffer(raw, dtype=np.uint8).reshape((height, width))
                    for y in range(height):
                        lines_out.append("".join(ASCII_CHARS[idx_map[y]]).rstrip())

                elif color_key in ("ansi16", "ansi256"):
                    half = width * height
                    idx_map = np.frombuffer(raw[:half], dtype=np.uint8).reshape((height, width))
                    col_map = np.frombuffer(raw[half:half * 2], dtype=np.uint8).reshape((height, width))
                    for y in range(height):
                        parts = []
                        row_idx = idx_map[y]
                        row_col = col_map[y]
                        for x in range(width):
                            parts.append(get_color_code(int(row_col[x])) + str(ASCII_CHARS[row_idx[x]]))
                        lines_out.append("".join(parts) + "\x1b[0m")

                else:
                    half = width * height
                    idx_map = np.frombuffer(raw[:half], dtype=np.uint8).reshape((height, width))
                    rgb = np.frombuffer(raw[half:half + half * 3], dtype=np.uint8).reshape((height, width, 3))
                    for y in range(height):
                        parts = []
                        row_idx = idx_map[y]
                        row_rgb = rgb[y]
                        for x in range(width):
                            r, g, b = int(row_rgb[x, 0]), int(row_rgb[x, 1]), int(row_rgb[x, 2])
                            key = ((r >> 2) << 12) | ((g >> 2) << 6) | (b >> 2)
                            code = color_cache.get(key)
                            if code is None:
                                rr, gg, bb = r & 0xFC, g & 0xFC, b & 0xFC
                                code = f"\x1b[38;2;{rr};{gg};{bb}m"
                                color_cache[key] = code
                            parts.append(code + str(ASCII_CHARS[row_idx[x]]))
                        lines_out.append("".join(parts) + "\x1b[0m")

                sys.stdout.write("\x1b[H" + "\r\n".join(lines_out))
                sys.stdout.flush()

                frame_index += 1
                target_time = start_time + frame_index * frame_delay
                sleep_time = target_time - time.perf_counter()
                if sleep_time > 0:
                    time.sleep(sleep_time)

    except KeyboardInterrupt:
        print(ct("cmd_interrupted"), flush=True)
    finally:
        if audio:
            audio.stop()
        sys.stdout.write("\x1b[?25h\r\n")
        sys.stdout.flush()

    print(ct("cmd_finished", frames=frame_index), flush=True)
    input(ct("cmd_press_enter"))


# 转换辅助函数
def quantize_color_16(rgb):
    h, w, _ = rgb.shape
    flat = rgb.reshape(-1, 3).astype(np.float32)
    out = np.empty(flat.shape[0], dtype=np.uint8)
    block = 8192
    for i in range(0, flat.shape[0], block):
        chunk = flat[i:i + block]
        dist = np.sum((chunk[:, None, :] - ANSI16_RGB[None, :, :]) ** 2, axis=2)
        out[i:i + block] = np.argmin(dist, axis=1).astype(np.uint8)
    return out.reshape((h, w))


def quantize_color_256(rgb):
    r = rgb[:, :, 0].astype(np.int32)
    g = rgb[:, :, 1].astype(np.int32)
    b = rgb[:, :, 2].astype(np.int32)

    r6 = np.round(r / 255.0 * 5).astype(np.int32)
    g6 = np.round(g / 255.0 * 5).astype(np.int32)
    b6 = np.round(b / 255.0 * 5).astype(np.int32)
    cube_idx = 16 + 36 * r6 + 6 * g6 + b6

    gray = np.round((r + g + b) / 3.0)
    gray_idx = 232 + np.clip(np.round((gray - 8) / 247.0 * 23), 0, 23).astype(np.int32)

    spread = np.maximum(np.maximum(np.abs(r - g), np.abs(g - b)), np.abs(r - b))
    result = np.where(spread < 16, gray_idx, cube_idx)
    return result.astype(np.uint8)


def build_frame_bytes(frame_bgr, target_w, target_h, color_key):
    resized = cv2.resize(frame_bgr, (target_w, target_h), interpolation=cv2.INTER_AREA)
    rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)

    if color_key == "truecolor48":
        rgb16 = rgb.astype(np.uint16) * 257
        rgb16 = np.clip((rgb16.astype(np.float32) - 32768.0) * 1.05 + 32768.0, 0, 65535).astype(np.uint16)
        bayer = np.array([
            [0, 8, 2, 10],
            [12, 4, 14, 6],
            [3, 11, 1, 9],
            [15, 7, 13, 5]
        ], dtype=np.float32) / 16.0 - 0.5
        h, w, _ = rgb16.shape
        tile = np.tile(bayer, (h // 4 + 1, w // 4 + 1))[:h, :w, None] * 2.0
        rgb8 = np.clip((rgb16 >> 8).astype(np.float32) + tile, 0, 255).astype(np.uint8)
    else:
        rgb8 = rgb

    lum = 0.299 * rgb8[:, :, 0] + 0.587 * rgb8[:, :, 1] + 0.114 * rgb8[:, :, 2]
    idx_map = np.clip((lum * (len(ASCII_CHARS) - 1) / 255.0), 0, len(ASCII_CHARS) - 1).astype(np.uint8)
    idx_bytes = idx_map.tobytes()

    if color_key == "mono":
        return idx_bytes
    elif color_key == "ansi16":
        return idx_bytes + quantize_color_16(rgb8).tobytes()
    elif color_key == "ansi256":
        return idx_bytes + quantize_color_256(rgb8).tobytes()
    else:
        return idx_bytes + rgb8.tobytes()


# 主 GUI
class VideoAsciiGUI:
    def __init__(self, root):
        self.root = root
        self.root.geometry("700x650")
        self.root.resizable(False, False)
        set_app_icon(self.root)

        self.is_working = False
        self.cancel_flag = False
        self.lang_display_to_code = {}

        top_frame = tk.Frame(root)
        top_frame.pack(fill="x", padx=12, pady=8)

        self.drop_area = tk.Label(
            top_frame, font=("Microsoft YaHei", 10),
            bg="#e8e8e8", height=4, relief="groove", bd=2
        )
        self.drop_area.pack(side="left", fill="x", expand=True)
        self.drop_area.drop_target_register(DND_FILES)
        self.drop_area.dnd_bind('<<Drop>>', self.on_drop)

        btn_frame = tk.Frame(top_frame)
        btn_frame.pack(side="right", padx=(8, 0))
        self.btn_choose = tk.Button(btn_frame, command=self.choose_file, width=16, height=2)
        self.btn_choose.pack(pady=2)
        self.btn_cancel = tk.Button(btn_frame, command=self.cancel_convert, width=16, height=2, state="disabled")
        self.btn_cancel.pack(pady=2)

        lang_frame = tk.Frame(root)
        lang_frame.pack(fill="x", padx=12, pady=2)
        self.lbl_lang = tk.Label(lang_frame)
        self.lbl_lang.pack(side="left")
        self.lang_combo = ttk.Combobox(lang_frame, width=18, state="readonly")
        self.lang_combo.pack(side="left", padx=6)
        self.lang_combo.bind("<<ComboboxSelected>>", self.on_lang_selected)
        self.btn_load_lang = tk.Button(lang_frame, command=self.load_lang_pack, width=16)
        self.btn_load_lang.pack(side="left", padx=4)

        self.opt_frame = tk.LabelFrame(root, padx=8, pady=8)
        self.opt_frame.pack(fill="x", padx=12, pady=4)

        self.lbl_width = tk.Label(self.opt_frame)
        self.lbl_width.grid(row=0, column=0, sticky="w", padx=4, pady=4)
        self.width_combo = ttk.Combobox(self.opt_frame, width=16, state="readonly")
        self.width_combo.grid(row=0, column=1, padx=4, pady=4)
        self.width_combo.bind("<<ComboboxSelected>>", self.on_width_change)
        self.custom_width_entry = tk.Entry(self.opt_frame, width=8)
        self.custom_width_entry.insert(0, "100")
        self.custom_width_entry.grid(row=0, column=2, padx=4, pady=4)
        self.lbl_custom_width = tk.Label(self.opt_frame)
        self.lbl_custom_width.grid(row=0, column=3, sticky="w", padx=4)

        self.lbl_color = tk.Label(self.opt_frame)
        self.lbl_color.grid(row=1, column=0, sticky="w", padx=4, pady=4)
        self.color_combo = ttk.Combobox(self.opt_frame, width=34, state="readonly")
        self.color_combo.grid(row=1, column=1, columnspan=2, sticky="w", padx=4, pady=4)

        self.lbl_fps = tk.Label(self.opt_frame)
        self.lbl_fps.grid(row=2, column=0, sticky="w", padx=4, pady=4)
        self.fps_combo = ttk.Combobox(self.opt_frame, width=16, state="readonly")
        self.fps_combo.grid(row=2, column=1, padx=4, pady=4)

        self.audio_var = tk.BooleanVar(value=True)
        self.chk_audio = tk.Checkbutton(self.opt_frame, variable=self.audio_var)
        self.chk_audio.grid(row=2, column=2, columnspan=2, sticky="w", padx=4)

        self.prog_frame = tk.LabelFrame(root, padx=8, pady=6)
        self.prog_frame.pack(fill="x", padx=12, pady=4)
        self.progress = ttk.Progressbar(self.prog_frame, orient="horizontal", length=640, mode="determinate")
        self.progress.pack(pady=4)
        self.status_lbl = tk.Label(self.prog_frame, anchor="w")
        self.status_lbl.pack(fill="x")
        self.eta_lbl = tk.Label(self.prog_frame, anchor="w")
        self.eta_lbl.pack(fill="x")

        self.log_frame = tk.LabelFrame(root, padx=6, pady=4)
        self.log_frame.pack(fill="both", expand=True, padx=12, pady=6)
        self.log_box = scrolledtext.ScrolledText(self.log_frame, height=16, font=("Consolas", 9), state='disabled')
        self.log_box.pack(fill="both", expand=True)

        self.refresh_language_ui(initial=True)
        self.log(I18N.t("log_started"))

    def update_window_title(self):
        base = I18N.t("app_title")
        self.root.title(
            f"{base} | {AUTHOR_NAME}  {BILIBILI_URL} {LICENSE_NAME} github：{GITHUB_URL}"
        )

    def refresh_language_ui(self, initial=False):
        self.update_window_title()

        self.lang_display_to_code.clear()
        display_list = []
        for code, pack in I18N.packs.items():
            disp = f"{pack.get('_name', code)} ({code})"
            display_list.append(disp)
            self.lang_display_to_code[disp] = code
        self.lang_combo['values'] = display_list
        current_disp = next(
            (d for d, c in self.lang_display_to_code.items() if c == I18N.current_code),
            display_list[0]
        )
        self.lang_combo.set(current_disp)

        self.drop_area.config(text=I18N.t("drop_hint"))
        self.btn_choose.config(text=I18N.t("btn_choose"))
        self.btn_cancel.config(text=I18N.t("btn_cancel"))
        self.lbl_lang.config(text=I18N.t("lbl_lang"))
        self.btn_load_lang.config(text=I18N.t("btn_load_lang"))

        self.opt_frame.config(text=I18N.t("opt_frame"))
        self.lbl_width.config(text=I18N.t("lbl_width"))
        self.lbl_custom_width.config(text=I18N.t("lbl_custom_width"))

        old_w_idx = self.width_combo.current() if not initial else 3
        if old_w_idx < 0:
            old_w_idx = 3
        w_vals = []
        levels = I18N.t("width_levels")
        for i, k in enumerate(WIDTH_KEYS):
            if k == "custom":
                w_vals.append(I18N.t("width_custom"))
            else:
                w_vals.append(f"{k} ({levels[i]})")
        self.width_combo['values'] = w_vals
        self.width_combo.current(min(old_w_idx, len(WIDTH_KEYS) - 1))

        old_c_idx = self.color_combo.current() if not initial else 3
        if old_c_idx < 0:
            old_c_idx = 3
        c_vals = [I18N.t(f"color_{k}") for k in COLOR_KEYS]
        self.color_combo['values'] = c_vals
        self.color_combo.current(min(old_c_idx, len(COLOR_KEYS) - 1))

        old_f_idx = self.fps_combo.current() if not initial else 0
        if old_f_idx < 0:
            old_f_idx = 0
        f_vals = [I18N.t("fps_follow") if k == "follow" else f"{k} FPS" for k in FPS_KEYS]
        self.fps_combo['values'] = f_vals
        self.fps_combo.current(min(old_f_idx, len(FPS_KEYS) - 1))

        self.chk_audio.config(text=I18N.t("chk_audio"))
        self.prog_frame.config(text=I18N.t("prog_frame"))
        if not self.is_working:
            self.status_lbl.config(text=I18N.t("status_wait"))
            self.eta_lbl.config(text=I18N.t("eta_init"))
        self.log_frame.config(text=I18N.t("log_frame"))

    def on_lang_selected(self, event=None):
        disp = self.lang_combo.get()
        code = self.lang_display_to_code.get(disp)
        if code and code in I18N.packs:
            I18N.current_code = code
            self.refresh_language_ui(initial=False)

    def load_lang_pack(self):
        path = filedialog.askopenfilename(
            title=I18N.t("lang_dialog_title"),
            filetypes=[("JSON", "*.json"), ("All Files", "*.*")]
        )
        if not path:
            return
        try:
            code, name = I18N.load_external_pack(path)
            I18N.current_code = code
            self.refresh_language_ui(initial=False)
            self.log(I18N.t("lang_loaded", name=name, code=code))
        except Exception as e:
            self.log(I18N.t("lang_load_fail", err=str(e)))
            messagebox.showerror(I18N.t("err_title"), str(e))

    def on_width_change(self, event=None):
        idx = self.width_combo.current()
        if 0 <= idx < len(WIDTH_KEYS):
            k = WIDTH_KEYS[idx]
            if k != "custom":
                self.custom_width_entry.delete(0, tk.END)
                self.custom_width_entry.insert(0, k)

    def log(self, msg):
        def append():
            self.log_box.config(state='normal')
            self.log_box.insert(tk.END, msg + "\n")
            self.log_box.see(tk.END)
            self.log_box.config(state='disabled')
        self.root.after(0, append)

    def choose_file(self):
        path = filedialog.askopenfilename(
            title=I18N.t("btn_choose"),
            filetypes=[
                ("Video Files", "*.mp4 *.avi *.mkv *.mov *.wmv *.flv *.webm *.m4v *.ts"),
                ("All Files", "*.*")
            ]
        )
        if path:
            self.start_convert(path)

    def on_drop(self, event):
        files = self.root.tk.splitlist(event.data)
        if files:
            self.start_convert(files[0])

    def get_target_width(self):
        try:
            w = int(self.custom_width_entry.get().strip())
            return max(20, min(300, w))
        except Exception:
            return 100

    def start_convert(self, video_path):
        if self.is_working:
            self.log(I18N.t("log_busy"))
            return
        if not os.path.isfile(video_path):
            self.log(I18N.t("log_no_file", path=video_path))
            return

        self.is_working = True
        self.cancel_flag = False
        self.btn_cancel.config(state="normal")
        self.progress['value'] = 0
        self.status_lbl.config(text=I18N.t("status_prepare"))
        self.eta_lbl.config(text=I18N.t("eta_init"))

        target_width = self.get_target_width()
        c_idx = self.color_combo.current()
        color_key = COLOR_KEYS[c_idx] if 0 <= c_idx < len(COLOR_KEYS) else "truecolor24"
        f_idx = self.fps_combo.current()
        fps_key = FPS_KEYS[f_idx] if 0 <= f_idx < len(FPS_KEYS) else "follow"
        play_audio = self.audio_var.get()

        threading.Thread(
            target=self.convert_worker,
            args=(video_path, target_width, color_key, fps_key, play_audio),
            daemon=True
        ).start()

    def cancel_convert(self):
        if self.is_working:
            self.cancel_flag = True
            self.log(I18N.t("log_cancel_req"))

    def update_eta_ui(self, percent, elapsed, eta, total_est, play_duration, status_text):
        self.progress['value'] = percent
        self.status_lbl.config(text=status_text)
        self.eta_lbl.config(text=I18N.t(
            "eta_fmt",
            elapsed=format_time(elapsed),
            eta=format_time(eta),
            total=format_time(total_est),
            play=format_time(play_duration)
        ))

    def convert_worker(self, video_path, target_width, color_key, fps_key, play_audio):
        lang_code_snapshot = I18N.current_code
        self.log(I18N.t("log_received", path=video_path))

        open_path = video_path
        temp_ascii_copy = None
        try:
            video_path.encode('ascii')
        except UnicodeEncodeError:
            temp_dir = tempfile.gettempdir()
            ext = os.path.splitext(video_path)[1]
            temp_ascii_copy = os.path.join(temp_dir, f"input_video_{int(time.time())}{ext}")
            self.log(I18N.t("log_non_ascii", path=temp_ascii_copy))
            shutil.copyfile(video_path, temp_ascii_copy)
            open_path = temp_ascii_copy

        cap = cv2.VideoCapture(open_path)
        if not cap.isOpened():
            self.log(I18N.t("log_open_fail"))
            self.finish_error()
            return

        raw_fps = cap.get(cv2.CAP_PROP_FPS)
        if raw_fps <= 0 or raw_fps > 240:
            raw_fps = 25.0
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        orig_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        orig_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        max_fps = raw_fps if fps_key == "follow" else float(fps_key)
        step = max(1, int(round(raw_fps / max_fps)))
        play_fps = raw_fps / step

        target_h = max(1, int(round(target_width * (orig_h / max(orig_w, 1)) * 0.5)))

        color_display = I18N.packs.get(lang_code_snapshot, {}).get(f"color_{color_key}", color_key)
        self.log(I18N.t("log_video_info", w=orig_w, h=orig_h, fps=raw_fps, frames=total_frames))
        self.log(I18N.t("log_config", w=target_width, h=target_h, color=color_display, step=step, fps=play_fps))
        self.log(I18N.t("log_audio", state=I18N.t("state_on") if play_audio else I18N.t("state_off")))

        temp_dir = tempfile.gettempdir()
        stamp = int(time.time())
        cache_file = os.path.join(temp_dir, f"ascii_cache_{stamp}.bin")
        meta_file = os.path.join(temp_dir, f"ascii_cache_{stamp}.json")

        if color_key == "mono":
            frame_bytes = target_width * target_h
        elif color_key in ("ansi16", "ansi256"):
            frame_bytes = target_width * target_h * 2
        else:
            frame_bytes = target_width * target_h * 4

        estimated_target_frames = max(1, total_frames // step)
        estimated_play_duration = estimated_target_frames / max(play_fps, 0.1)
        self.log(I18N.t("log_est_size", mb=estimated_target_frames * frame_bytes / (1024 * 1024)))

        frame_idx = 0
        written_frames = 0
        start_time = time.perf_counter()

        try:
            with open(cache_file, 'wb') as f:
                while True:
                    if self.cancel_flag:
                        self.log(I18N.t("log_canceled"))
                        break

                    ret, frame_bgr = cap.read()
                    if not ret:
                        break

                    if frame_idx % step == 0:
                        data = build_frame_bytes(frame_bgr, target_width, target_h, color_key)
                        f.write(data)
                        written_frames += 1

                        if written_frames % 30 == 0 or frame_idx == total_frames - 1:
                            elapsed = time.perf_counter() - start_time
                            speed = written_frames / max(elapsed, 1e-6)
                            remain = max(0, estimated_target_frames - written_frames)
                            eta = remain / max(speed, 1e-6)
                            total_est = elapsed + eta
                            pct = min(100.0, written_frames / estimated_target_frames * 100.0)
                            status = I18N.t(
                                "status_converting",
                                cur=written_frames, total=estimated_target_frames,
                                pct=pct, speed=speed
                            )
                            self.root.after(
                                0, self.update_eta_ui,
                                pct, elapsed, eta, total_est, estimated_play_duration, status
                            )
                            self.log(I18N.t(
                                "log_progress",
                                status=status, elapsed=format_time(elapsed), eta=format_time(eta)
                            ))

                    frame_idx += 1
        except Exception as e:
            self.log(I18N.t("log_convert_err", err=str(e)))
            cap.release()
            self.cleanup_temp(temp_ascii_copy)
            self.finish_error()
            return
        finally:
            cap.release()

        self.cleanup_temp(temp_ascii_copy)

        if self.cancel_flag or written_frames == 0:
            self.cleanup_file(cache_file)
            self.log(I18N.t("log_aborted"))
            self.finish_error(silent=True)
            return

        elapsed_total = time.perf_counter() - start_time
        final_play_duration = written_frames / max(play_fps, 0.1)
        cache_size_mb = os.path.getsize(cache_file) / (1024 * 1024)
        self.log(I18N.t(
            "log_convert_done",
            frames=written_frames,
            elapsed=format_time(elapsed_total),
            mb=cache_size_mb
        ))
        self.log(I18N.t("log_play_dur", dur=format_time(final_play_duration)))

        cmd_strings = {
            k: I18N.packs.get(lang_code_snapshot, {}).get(k, BUILTIN_LANG_PACKS["zh_CN"].get(k, k))
            for k in [
                "cmd_title_prefix", "cmd_playing", "cmd_mode_info", "cmd_est_dur",
                "cmd_ctrl_c", "cmd_interrupted", "cmd_finished", "cmd_press_enter",
                "audio_started", "audio_ffplay", "audio_none", "audio_skip"
            ]
        }

        meta = {
            "width": target_width,
            "height": target_h,
            "fps": play_fps,
            "color_key": color_key,
            "lang_code": lang_code_snapshot,
            "cmd_strings": cmd_strings,
            "video_path": video_path,
            "play_audio": play_audio,
            "written_frames": written_frames,
            "frame_bytes": frame_bytes,
            "watermark": CODE_WATERMARK,
            "version": APP_VERSION
        }
        with open(meta_file, 'w', encoding='utf-8') as mf:
            json.dump(meta, mf, ensure_ascii=False, indent=2)

        self.root.after(
            0, self.update_eta_ui,
            100.0, elapsed_total, 0.0, elapsed_total, final_play_duration,
            I18N.t("status_done_launch", dur=format_time(final_play_duration))
        )

        self.launch_cmd(meta_file, cache_file)

    def cleanup_temp(self, path):
        if path and os.path.exists(path):
            try:
                os.remove(path)
            except Exception:
                pass

    def cleanup_file(self, path):
        if path and os.path.exists(path):
            try:
                os.remove(path)
            except Exception:
                pass

    def launch_cmd(self, meta_file, cache_file):
        script_path = os.path.abspath(__file__)
        self.log(I18N.t("log_launching"))

        if os.name == 'nt':
            if getattr(sys, 'frozen', False):
                exe_path = sys.executable
                cmd = (
                    f'start "ASCII Player" cmd /c '
                    f'""{exe_path}" --play "{meta_file}" "{cache_file}""'
                )
            else:
                cmd = (
                    f'start "ASCII Player" cmd /c '
                    f'""{sys.executable}" "{script_path}" --play "{meta_file}" "{cache_file}""'
                )
            proc = subprocess.Popen(cmd, shell=True)
        else:
            if getattr(sys, 'frozen', False):
                proc = subprocess.Popen([
                    'xterm', '-e', sys.executable, '--play', meta_file, cache_file
                ])
            else:
                proc = subprocess.Popen([
                    'xterm', '-e', sys.executable, script_path, '--play', meta_file, cache_file
                ])

        self.log(I18N.t("log_cmd_pid", pid=proc.pid))
        self.root.after(800, self.reset_state)

    def reset_state(self):
        self.is_working = False
        self.btn_cancel.config(state="disabled")
        self.log(I18N.t("log_ready_next"))

    def finish_error(self, silent=False):
        self.is_working = False
        self.btn_cancel.config(state="disabled")
        if not silent:
            self.root.after(0, lambda: messagebox.showerror(I18N.t("err_title"), I18N.t("err_msg")))


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "--play":
        play_in_cmd(sys.argv[2], sys.argv[3])
    else:
        root = TkinterDnD.Tk()
        app = VideoAsciiGUI(root)
        root.mainloop()