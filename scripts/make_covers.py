"""
Multi-Theme, Multi-Ratio Cover Generator (HTML/CSS + Playwright Cross-Platform Browser).

Supports 4 built-in themes (`electric_blue`, `crimson_dark`, `emerald_fresh`, `violet_tech`)
and optional `--spark` / `--corner-tag` badges (pass empty string "" to hide cleanly).

Generates zero-crop covers for Douyin & Bilibili + visual inspection sheet:
  - cover_16x9.jpg / .png (1920x1080, Bilibili 个人空间封面)
  - cover_4x3.jpg  / .png (1440x1080, Douyin 横封面4:3 + Bilibili 首页推荐封面4:3)
  - cover_3x4.jpg  / .png (1080x1440, Douyin 竖封面3:4)
  - covers_preview.jpg    (side-by-side preview sheet)
"""
import argparse
import base64
import html as html_lib
import os
import sys
from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from media_utils import (
    find_font,
    get_cjk_sans_candidates,
    get_cjk_title_candidates,
    launch_browser_with_fallback,
)

THEMES = {
    "electric_blue": {
        "bg": "#1b6fe8",
        "ribbon": "linear-gradient(102deg, rgba(16,90,224,0.94) 0%, rgba(28,142,250,0.86) 60%, rgba(28,142,250,0.28) 100%)",
        "top_line": "#ffe94d",
        "spark_grad": "linear-gradient(135deg, #ff5e3a, #ff2a68)",
        "corner_color": "#0e53b8",
        "stroke_color": "#092e78",
        "pill_bg": "#ffe94d",
        "pill_fg": "#0b3480",
    },
    "crimson_dark": {
        "bg": "#240a0e",
        "ribbon": "linear-gradient(102deg, rgba(168,18,38,0.95) 0%, rgba(220,45,58,0.86) 62%, rgba(220,45,58,0.28) 100%)",
        "top_line": "#ffd24c",
        "spark_grad": "linear-gradient(135deg, #ff7a18, #e52d27)",
        "corner_color": "#9b111e",
        "stroke_color": "#45060d",
        "pill_bg": "#ffd24c",
        "pill_fg": "#5a0912",
    },
    "emerald_fresh": {
        "bg": "#0b5c42",
        "ribbon": "linear-gradient(102deg, rgba(10,122,82,0.94) 0%, rgba(24,168,112,0.85) 60%, rgba(24,168,112,0.26) 100%)",
        "top_line": "#f5ff59",
        "spark_grad": "linear-gradient(135deg, #00b4db, #0083b0)",
        "corner_color": "#086646",
        "stroke_color": "#053b28",
        "pill_bg": "#f5ff59",
        "pill_fg": "#063f2b",
    },
    "violet_tech": {
        "bg": "#1e1248",
        "ribbon": "linear-gradient(102deg, rgba(72,30,175,0.94) 0%, rgba(124,58,237,0.85) 60%, rgba(124,58,237,0.28) 100%)",
        "top_line": "#4df7ff",
        "spark_grad": "linear-gradient(135deg, #ec4899, #8b5cf6)",
        "corner_color": "#4c1d95",
        "stroke_color": "#1e0b4b",
        "pill_bg": "#4df7ff",
        "pill_fg": "#1e0b4b",
    },
}


def file_to_data_uri(path, mime=None):
    if mime is None:
        ext = os.path.splitext(path)[1].lower().lstrip(".")
        mime = "image/jpeg" if ext in ("jpg", "jpeg") else "image/png"
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def build_style_c_html(
    w,
    h,
    hero_uri,
    title_font_uri,
    sans_font_uri,
    spark_tag,
    corner_tag,
    main_title,
    highlight_pill,
    sub_text,
    layout_kind,
    theme="electric_blue",
    hero_pos_override=None,
):
    th_cfg = THEMES.get(theme, THEMES["electric_blue"])

    if layout_kind == "16x9":
        hero_pos = hero_pos_override or "center 16%"
        bar_h, bar_bottom, skew = "436px", "-28px", "-2.6deg"
        spark_fs, spark_pad, spark_top, spark_left = "60px", "10px 38px", "40px", "48px"
        corner_fs, corner_top, corner_right = "34px", "48px", "52px"
        content_left, content_right, content_bottom, content_align = "66px", "60px", "92px", "flex-start"
        title_fs, stroke_w, pill_fs, sub_fs = "198px", "24px", "54px", "66px"
        row_dir, row_gap, sub_extra = "row", "24px", ""
    elif layout_kind == "4x3":
        hero_pos = hero_pos_override or "center 13%"
        bar_h, bar_bottom, skew = "424px", "-25px", "-3.2deg"
        spark_fs, spark_pad, spark_top, spark_left = "56px", "10px 34px", "38px", "42px"
        corner_fs, corner_top, corner_right = "32px", "48px", "44px"
        content_left, content_right, content_bottom, content_align = "54px", "44px", "92px", "flex-start"
        title_fs, stroke_w, pill_fs, sub_fs = "174px", "22px", "48px", "58px"
        row_dir, row_gap, sub_extra = "row", "20px", ""
    elif layout_kind == "9x16":
        hero_pos = hero_pos_override or "center 18%"
        bar_h, bar_bottom, skew = "680px", "-42px", "-3.2deg"
        spark_fs, spark_pad, spark_top, spark_left = "54px", "10px 32px", "64px", "40px"
        corner_fs, corner_top, corner_right = "30px", "72px", "40px"
        content_left, content_right, content_bottom, content_align = "44px", "44px", "240px", "center"
        title_fs, stroke_w, pill_fs, sub_fs = "136px", "20px", "48px", "54px"
        row_dir, row_gap, sub_extra = "column", "18px", "text-align: center;"
    else:
        hero_pos = hero_pos_override or "74% 12%"
        bar_h, bar_bottom, skew = "546px", "-34px", "-3.5deg"
        spark_fs, spark_pad, spark_top, spark_left = "52px", "10px 30px", "44px", "36px"
        corner_fs, corner_top, corner_right = "30px", "52px", "36px"
        content_left, content_right, content_bottom, content_align = "40px", "40px", "126px", "center"
        title_fs, stroke_w, pill_fs, sub_fs = "138px", "20px", "48px", "54px"
        row_dir, row_gap, sub_extra = "column", "16px", "text-align: center;"

    font_faces = []
    if title_font_uri:
        font_faces.append(f"@font-face {{ font-family: 'TitleFont'; src: url('{title_font_uri}'); font-weight: 400 900; }}")
    if sans_font_uri:
        font_faces.append(f"@font-face {{ font-family: 'SansFont'; src: url('{sans_font_uri}'); font-weight: 100 900; }}")

    title_family = "'TitleFont', 'SansFont', 'Microsoft YaHei', sans-serif" if title_font_uri else "'SansFont', 'Microsoft YaHei', sans-serif"
    sans_family = "'SansFont', 'Microsoft YaHei', sans-serif"

    spark_html = f'<div class="spark-tag">{html_lib.escape(spark_tag)}</div>' if (spark_tag and spark_tag.strip()) else ""
    corner_html = f'<div class="corner-tag">{html_lib.escape(corner_tag)}</div>' if (corner_tag and corner_tag.strip()) else ""
    pill_html = f'<div class="pill-hl">{html_lib.escape(highlight_pill)}</div>' if (highlight_pill and highlight_pill.strip()) else ""

    sc = th_cfg["stroke_color"]
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<style>
  {chr(10).join(font_faces)}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: {w}px; height: {h}px; overflow: hidden; position: relative;
    font-family: {sans_family};
    background: {th_cfg['bg']};
  }}
  .bg {{
    position: absolute; inset: 0;
    background: url('{hero_uri}') {hero_pos} / cover no-repeat;
    filter: brightness(0.99) saturate(1.12) contrast(1.05);
  }}
  .diag-bar {{
    position: absolute; left: -50px; right: -50px; bottom: {bar_bottom}; height: {bar_h};
    background: {th_cfg['ribbon']};
    transform: skewY({skew});
    border-top: 9px solid {th_cfg['top_line']};
    box-shadow: 0 -10px 30px rgba(0, 0, 0, 0.34);
  }}
  .spark-tag {{
    position: absolute; top: {spark_top}; left: {spark_left};
    background: {th_cfg['spark_grad']};
    color: #ffffff; font-family: {title_family};
    font-size: {spark_fs}; padding: {spark_pad}; border-radius: 16px;
    border: 5px solid #ffffff;
    transform: rotate(-3deg);
    box-shadow: 0 10px 24px rgba(0, 0, 0, 0.36);
    letter-spacing: 3px;
    white-space: nowrap;
  }}
  .corner-tag {{
    position: absolute; top: {corner_top}; right: {corner_right};
    background: rgba(255, 255, 255, 0.94); color: {th_cfg['corner_color']};
    font-size: {corner_fs}; font-weight: 900; padding: 10px 26px; border-radius: 999px;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.22);
    white-space: nowrap;
  }}
  .content {{
    position: absolute; left: {content_left}; right: {content_right}; bottom: {content_bottom};
    display: flex; flex-direction: column; align-items: {content_align}; gap: 14px;
    {sub_extra}
  }}
  .line1 {{
    position: relative; font-family: {title_family}; font-weight: 900;
    font-size: {title_fs}; line-height: 1.02; letter-spacing: 3px;
    white-space: nowrap;
  }}
  .line1 .s {{
    position: absolute; inset: 0; color: {sc};
    -webkit-text-stroke: {stroke_w} {sc};
    filter: drop-shadow(6px 10px 0 rgba(0, 0, 0, 0.45));
  }}
  .line1 .f {{
    position: relative;
    background: linear-gradient(180deg, #ffffff 0%, #fff48c 45%, #ffca1a 100%);
    -webkit-background-clip: text; color: transparent;
  }}
  .line2-row {{
    display: flex; flex-direction: {row_dir}; align-items: center; gap: {row_gap};
  }}
  .pill-hl {{
    background: {th_cfg['pill_bg']}; color: {th_cfg['pill_fg']};
    font-family: {title_family}; font-weight: 900;
    font-size: {pill_fs}; padding: 6px 28px; border-radius: 14px;
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.34);
    white-space: nowrap;
  }}
  .line2 {{
    font-family: {sans_family}; font-weight: 900;
    font-size: {sub_fs}; color: #ffffff; letter-spacing: 2px;
    text-shadow: 4px 4px 0 {sc}, -2px -2px 0 {sc}, 2px -2px 0 {sc}, -2px 2px 0 {sc};
    white-space: nowrap;
  }}
</style>
</head>
<body>
  <div class="bg"></div>
  {spark_html}
  {corner_html}
  <div class="diag-bar"></div>
  <div class="content">
    <div class="line1">
      <span class="s">{html_lib.escape(main_title)}</span>
      <span class="f">{html_lib.escape(main_title)}</span>
    </div>
    <div class="line2-row">
      {pill_html}
      <div class="line2">{html_lib.escape(sub_text)}</div>
    </div>
  </div>
</body>
</html>"""


def _draw_preview_safe_zones(im, kind, font):
    rgba = im.convert("RGBA")
    ov = Image.new("RGBA", rgba.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    w, h = rgba.size
    if kind == "9x16":
        zone_h = int(round(h * (240.0 / 1920.0)))
        left_w = int(round(w * 0.62))
        d.rectangle([0, h - zone_h, left_w, h], fill=(255, 68, 68, 82), outline=(255, 224, 64, 240), width=3)
        d.text((10, h - zone_h + 8), "♡ 底部文案/点赞避让区", fill=(255, 248, 180, 255), font=font)
        rw = int(round(w * 0.14))
        d.rectangle([w - rw, int(h * 0.45), w, int(h * 0.85)], fill=(255, 68, 68, 72), outline=(255, 224, 64, 220), width=2)
        d.text((w - rw + 4, int(h * 0.45) + 6), "右侧按钮", fill=(255, 248, 180, 255), font=font)
        return Image.alpha_composite(rgba, ov).convert("RGB")

    zone_h = int(round(h * (126.0 / 1440.0 if kind == "3x4" else 92.0 / 1080.0)))
    left_w = int(round(w * (0.42 if kind == "3x4" else 0.28)))
    d.rectangle([0, h - zone_h, left_w, h], fill=(255, 68, 68, 82), outline=(255, 224, 64, 240), width=3)
    lbl = "♡ 点赞安全避让区" if kind == "3x4" else "♡ 点赞/播放避让区"
    d.text((10, h - zone_h + 8), lbl, fill=(255, 248, 180, 255), font=font)
    if kind in ("16x9", "4x3"):
        right_w = int(round(w * 0.18))
        d.rectangle([w - right_w, h - zone_h, w, h], fill=(255, 68, 68, 82), outline=(255, 224, 64, 240), width=3)
        d.text((w - right_w + 10, h - zone_h + 8), "时长避让区", fill=(255, 248, 180, 255), font=font)
    return Image.alpha_composite(rgba, ov).convert("RGB")


def generate_covers(
    out_dir,
    hero_img,
    spark_tag="1分钟省流",
    corner_tag="干货分享",
    main_title="核心结论速览!",
    highlight_pill="重点亮点",
    sub_text="实测对比 · 实用规划",
    theme="electric_blue",
    hero_pos_3x4=None,
    title_font=None,
    sans_font=None,
    browser_channel="auto",
    draw_safe_guides=False,
    include_9x16=False,
    hero_pos_9x16=None,
):
    os.makedirs(out_dir, exist_ok=True)
    hero_uri = file_to_data_uri(hero_img)
    t_path = find_font(([title_font] if title_font else []) + get_cjk_title_candidates(), env_var="FONT_TITLE")
    s_path = find_font(([sans_font] if sans_font else []) + get_cjk_sans_candidates(), env_var="FONT_SANS_VF")
    title_uri = file_to_data_uri(t_path, "font/ttf") if (t_path and t_path.lower().endswith((".ttf", ".otf"))) else ""
    sans_uri = file_to_data_uri(s_path, "font/ttf") if (s_path and s_path.lower().endswith((".ttf", ".otf"))) else ""

    specs = [
        ("16x9", 1920, 1080, os.path.join(out_dir, "cover_16x9"), "16:9 B站个人空间 (1920x1080)", None),
        ("4x3",  1440, 1080, os.path.join(out_dir, "cover_4x3"),  "4:3 抖音横封 & B站首页 (1440x1080)", None),
        ("3x4",  1080, 1440, os.path.join(out_dir, "cover_3x4"),  "3:4 抖音竖封 (1080x1440)", hero_pos_3x4),
    ]
    if include_9x16:
        specs.append(("9x16", 1080, 1920, os.path.join(out_dir, "cover_9x16"), "9:16 竖屏全屏封面 (1080x1920)", hero_pos_9x16))

    with sync_playwright() as p:
        browser = launch_browser_with_fallback(p, preferred_channel=browser_channel, headless=True)
        for kind, w, h, stem, _, pos_ovr in specs:
            page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            html = build_style_c_html(
                w, h, hero_uri, title_uri, sans_uri,
                spark_tag, corner_tag, main_title, highlight_pill, sub_text,
                kind, theme=theme, hero_pos_override=pos_ovr,
            )
            page.set_content(html, wait_until="load")
            page.evaluate("() => document.fonts.ready")
            page.wait_for_timeout(300)
            png_path = stem + ".png"
            jpg_path = stem + ".jpg"
            page.screenshot(path=png_path, type="png")
            page.close()
            Image.open(png_path).convert("RGB").save(jpg_path, quality=95)
            print(f"COVER_SAVED: {kind} -> {jpg_path}")
        browser.close()

    th = 720
    tiles = []
    for kind, w, h, stem, lbl, _ in specs:
        im = Image.open(stem + ".jpg").convert("RGB")
        resized = im.resize((int(round(th * w / h)), th), Image.Resampling.LANCZOS)
        tiles.append((kind, resized, lbl))
    pad, header_h = 24, 62
    total_w = sum(t[1].width for t in tiles) + pad * (len(tiles) + 1)
    sheet = Image.new("RGB", (total_w, th + header_h + pad), (242, 246, 252))
    draw = ImageDraw.Draw(sheet)
    lbl_fp = find_font(get_cjk_sans_candidates())
    try:
        lbl_font = ImageFont.truetype(lbl_fp, 28) if lbl_fp else ImageFont.load_default()
        guide_font = ImageFont.truetype(lbl_fp, 18) if lbl_fp else ImageFont.load_default()
    except Exception:
        lbl_font = ImageFont.load_default()
        guide_font = lbl_font
    x = pad
    for kind, im, lbl in tiles:
        draw.text((x + 4, 18), lbl, fill=(14, 52, 118), font=lbl_font)
        tile = _draw_preview_safe_zones(im, kind, guide_font) if draw_safe_guides else im
        sheet.paste(tile, (x, header_h))
        x += im.width + pad
    preview = os.path.join(out_dir, "covers_preview.jpg")
    sheet.save(preview, quality=94)
    print("COVERS_PREVIEW:", preview)
    res = {f"cover_{kind}": stem + ".jpg" for kind, _, _, stem, _, _ in specs}
    res["preview"] = preview
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Multi-Theme Multi-Ratio Cover Generator (16:9 + 4:3 + 3:4 + optional 9:16)")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--hero", required=True)
    ap.add_argument("--theme", default="electric_blue", choices=sorted(THEMES.keys()))
    ap.add_argument("--spark", "--badge", dest="spark", default="1分钟省流", help="Top-left sticker ('' to hide)")
    ap.add_argument("--corner-tag", "--game-tag", dest="corner_tag", default="干货分享", help="Top-right pill ('' to hide)")
    ap.add_argument("--title", default="核心结论速览!")
    ap.add_argument("--pill", default="重点亮点")
    ap.add_argument("--sub", default="实测对比 · 实用规划")
    ap.add_argument("--hero-pos-3x4", default=None)
    ap.add_argument("--include-9x16", action="store_true", help="Also generate optional 9:16 (1080x1920) vertical cover")
    ap.add_argument("--hero-pos-9x16", default=None, help="Optional CSS object-position for 9:16 cover")
    ap.add_argument("--title-font", default=None)
    ap.add_argument("--sans-font", default=None)
    ap.add_argument("--browser-channel", default="auto", help="auto | chrome | msedge | chromium")
    ap.add_argument("--safe-zone-guide", action="store_true", help="Overlay bottom-left like/play & duration safe zones on covers_preview.jpg")
    args = ap.parse_args()
    generate_covers(
        args.out_dir,
        args.hero,
        spark_tag=args.spark,
        corner_tag=args.corner_tag,
        main_title=args.title,
        highlight_pill=args.pill,
        sub_text=args.sub,
        theme=args.theme,
        hero_pos_3x4=args.hero_pos_3x4,
        title_font=args.title_font,
        sans_font=args.sans_font,
        browser_channel=args.browser_channel,
        draw_safe_guides=args.safe_zone_guide,
        include_9x16=args.include_9x16,
        hero_pos_9x16=args.hero_pos_9x16,
    )
