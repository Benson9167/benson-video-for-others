"""
One-click Cross-Platform Environment Doctor for `benson-video-for-others`.
Checks Python, FFmpeg/FFprobe, required Python packages, browser availability, CJK fonts,
and optional packages (edge-tts, yt-dlp, faster-whisper).
"""
import importlib
import os
import platform
import shutil
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from media_utils import (
    detect_chrome_executable,
    find_font,
    get_cjk_sans_candidates,
    get_ffmpeg,
    get_ffprobe,
)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def _install_hint(pkg_kind):
    sys_name = platform.system().lower()
    if pkg_kind == "ffmpeg":
        if sys_name == "windows":
            return "winget install Gyan.FFmpeg  (或将 ffmpeg/bin 加入 PATH)"
        if sys_name == "darwin":
            return "brew install ffmpeg"
        return "sudo apt install -y ffmpeg"
    if pkg_kind == "browser":
        return "安装 Google Chrome，或运行：playwright install chromium"
    return ""


def main():
    print(f"=== Benson Video for Others · 环境体检 ({platform.system()} {platform.release()}) ===")
    issues = 0

    # 1. Python
    py_ver = sys.version_info
    py_ok = (py_ver.major, py_ver.minor) >= (3, 10)
    print(f"[{'OK' if py_ok else 'FAIL'}] Python {py_ver.major}.{py_ver.minor}.{py_ver.micro} (建议 >= 3.10)")
    if not py_ok:
        issues += 1

    # 2. FFmpeg / FFprobe
    for name, fn in (("ffmpeg", get_ffmpeg), ("ffprobe", get_ffprobe)):
        try:
            p = fn()
            print(f"[OK] {name}: {p}")
        except Exception:
            print(f"[FAIL] 缺少 {name} -> 安装建议：{ _install_hint('ffmpeg') }")
            issues += 1

    # 3. Core Python packages
    for mod, pip_name in (
        ("playwright", "playwright"),
        ("PIL", "Pillow"),
        ("cv2", "opencv-python"),
        ("numpy", "numpy"),
    ):
        try:
            importlib.import_module(mod)
            print(f"[OK] Python 包 {pip_name}")
        except Exception:
            print(f"[FAIL] 缺少 Python 包 {pip_name} -> pip install {pip_name}")
            issues += 1

    # 4. Browser availability
    chrome_exe = detect_chrome_executable()
    edge_exe = shutil.which("msedge") or (
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        if sys.platform.startswith("win")
        and os.path.exists(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
        else None
    )
    pw_ok = False
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            pw_ok = os.path.exists(p.chromium.executable_path)
    except Exception:
        pw_ok = False

    if chrome_exe:
        print(f"[OK] Chrome 浏览器: {chrome_exe}")
    elif edge_exe:
        print(f"[OK] Edge 浏览器: {edge_exe} (accounts.json 保持 browser_channel=\"auto\" 即可)")
    elif pw_ok:
        print("[OK] Playwright Chromium 已安装")
    else:
        print(f"[WARN] 未检测到 Chrome/Edge 或 Playwright Chromium -> { _install_hint('browser') }")

    # 5. CJK Font
    font_p = find_font(get_cjk_sans_candidates(), env_var="FONT_SANS_VF")
    if font_p:
        print(f"[OK] 中文字体: {font_p}")
    else:
        print("[WARN] 未在默认系统目录找到常见中文字体，可通过环境变量 FONT_SANS_VF 指定 .ttf/.ttc")

    # 6. Optional modules
    print("\n--- 可选增强组件（按需安装）---")
    for mod, pip_name, purpose in (
        ("edge_tts", "edge-tts", "免费零门槛 AI 配音"),
        ("yt_dlp", "yt-dlp", "B站参考视频拉取 (fetch_bili_media.py)"),
        ("faster_whisper", "faster-whisper", "自动导出词级字幕时间戳"),
    ):
        try:
            importlib.import_module(mod)
            print(f"  [INSTALLED] {pip_name} ({purpose})")
        except Exception:
            if mod == "yt_dlp" and shutil.which("yt-dlp"):
                print(f"  [INSTALLED] yt-dlp CLI ({purpose})")
            else:
                print(f"  [OPTIONAL ] 未安装 {pip_name} -> pip install {pip_name}  # {purpose}")

    if issues == 0:
        print("\n[PASS] 核心运行环境齐全，可以开始使用！")
        return 0
    print(f"\n[BLOCKED] 发现 {issues} 项核心依赖缺失，请先按上方提示安装后再试。")
    return 1


if __name__ == "__main__":
    sys.exit(main())
