"""
Cross-platform FFmpeg/FFprobe, CJK Font, Browser Detection & Fallback Helpers
for `benson-video-for-others` (Windows / macOS / Linux).
"""
import os
import platform
import shutil
import sys


def get_ffmpeg():
    cand = os.environ.get("FFMPEG_BIN", "").strip()
    if cand and os.path.exists(cand):
        return cand
    found = shutil.which("ffmpeg")
    if found:
        return found
    raise FileNotFoundError(
        "未找到 ffmpeg。请将 ffmpeg 加入系统 PATH，或设置环境变量 FFMPEG_BIN。"
    )


def get_ffprobe():
    cand = os.environ.get("FFPROBE_BIN", "").strip()
    if cand and os.path.exists(cand):
        return cand
    found = shutil.which("ffprobe")
    if found:
        return found
    ff = os.environ.get("FFMPEG_BIN", "").strip()
    if ff:
        sibling = os.path.join(os.path.dirname(ff), "ffprobe.exe" if os.name == "nt" else "ffprobe")
        if os.path.exists(sibling):
            return sibling
    raise FileNotFoundError(
        "未找到 ffprobe。请将 ffprobe 加入系统 PATH，或设置环境变量 FFPROBE_BIN。"
    )


def find_font(candidates=None, env_var=None):
    if env_var:
        ev = os.environ.get(env_var, "").strip()
        if ev and os.path.exists(ev):
            return ev
    for p in (candidates or []):
        if p and os.path.exists(p):
            return p
    return None


def get_cjk_sans_candidates():
    return [
        r"C:\Windows\Fonts\NotoSansSC-VF.ttf",
        r"C:\Windows\Fonts\msyhbd.ttc",
        r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc",
    ]


def get_cjk_title_candidates():
    return [
        r"C:\Windows\Fonts\YouSheBiaoTiHei-2 1.ttf",
        r"C:\Windows\Fonts\YouSheBiaoTiHei.ttf",
        r"C:\Windows\Fonts\msyhbd.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        "/System/Library/Fonts/PingFang.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/noto-cjk/NotoSansCJK-Bold.ttc",
    ]


def get_default_ass_font_name():
    if sys.platform.startswith("win"):
        return "Microsoft YaHei"
    if sys.platform == "darwin":
        return "PingFang SC"
    return "Noto Sans CJK SC"


def get_default_videos_dir():
    home = os.path.expanduser("~")
    if sys.platform == "darwin":
        return os.path.join(home, "Movies")
    return os.path.join(home, "Videos")


def detect_chrome_executable():
    sys_name = platform.system().lower()
    if sys_name == "windows":
        cands = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
        ]
    elif sys_name == "darwin":
        cands = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    else:
        cands = [
            shutil.which("google-chrome"),
            shutil.which("google-chrome-stable"),
            shutil.which("chromium"),
            shutil.which("chromium-browser"),
        ]
    for c in cands:
        if c and os.path.exists(c):
            return c
    return None


def get_channel_candidates(preferred="auto"):
    pref = (preferred or "auto").strip().lower()
    if pref == "auto":
        if sys.platform.startswith("win"):
            return ["chrome", "msedge", None]
        return ["chrome", None]
    if pref in ("chromium", "bundled", "none"):
        return [None]
    return [pref, None]


def launch_browser_with_fallback(playwright_obj, preferred_channel="auto", headless=True):
    last_err = None
    for ch in get_channel_candidates(preferred_channel):
        try:
            kwargs = {"headless": headless}
            if ch:
                kwargs["channel"] = ch
            return playwright_obj.chromium.launch(**kwargs)
        except Exception as e:
            last_err = e
    raise RuntimeError(
        f"无法启动浏览器（尝试通道={get_channel_candidates(preferred_channel)}）：{last_err}\n"
        "请安装 Google Chrome，或运行 `playwright install chromium`。"
    )
