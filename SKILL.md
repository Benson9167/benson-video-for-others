---
name: benson-video-for-others
description: >-
  Universal, cross-platform (Windows / macOS / Linux) end-to-end short-video production and
  multi-account isolated Douyin/Bilibili auto-publishing workflow ("Benson Video for Others").
  Use whenever a user on any device or in any content niche (gaming, tech, tutorials, news,
  commentary) wants to run environment checks, fetch Bilibili reference footage, write concise
  voiceover scripts + plain script exports, generate voiceovers (edge-tts, human recording pause
  tightening, optional cloud/local cloning) with mandatory ear-check QA, clean up clips (audio
  strip, watermark crop/blur, custom corner label), render 16:9 or 4:3 videos with 30fps continuous
  chapter progress bars and -11.5 to -12.0 LUFS mastering, generate multi-theme 3-ratio covers
  (16:9 + 4:3 + 3:4), and publish via isolated Chrome/Chromium profiles with optional Douyin game
  handle attachment and randomized staggered batch scheduling.
---

# Benson Video for Others (`benson-video-for-others`)

跨设备（Windows / macOS / Linux）、跨品类的通用短视频端到端生产与双平台多号隔离发布工作流。

---

## 6 步通用工作流（可整套串行，也可任选单步独立调用）

### Step 0 · 环境体检（首次在新机器运行必跑）
```bash
python scripts/check_env.py
```
自动检查 Python 3.10+、`ffmpeg`/`ffprobe`、Playwright 浏览器可用性、中文字体及可选组件，并针对当前操作系统打印缺失项一键安装提示。

### Step 1 · 素材拉取与选镜拼图（按需）
支持使用本地素材，或通过 [scripts/fetch_bili_media.py](./scripts/fetch_bili_media.py) 检索并拉取公开 B 站参考片段，自动生成带时间戳的选镜拼图 `sheets/videos_sheet.jpg`：
```bash
python scripts/fetch_bili_media.py --work-dir work/ep01 --keywords "关键词1,关键词2" --max-per-kw 6
python scripts/fetch_bili_media.py --work-dir work/ep01 --bvids "BV1xxx,alias=BV1yyy" --download
```
用 `read_file` 检视 `sheets/videos_sheet.jpg`，记下与口播精准对位的时间戳。

### Step 2 · 口播稿与纯净素文案
1. 默认控时 **45–65 秒**（约 220–360 字），开头 3 秒直给钩子与结论，短句口语化。
2. 同步保存 **纯净素文案**（`voice_script_plain.txt`）：按标点断行（顿号不断行），去掉段落标题与括号说明，便于随时真人照念或局部补录。

### Step 3 · 配音生成 / 真人紧剪 + 必做亲耳听检 + 【4 选 1 返修闸门】
详规见 [references/audio-and-voice.md](./references/audio-and-voice.md)，工具见 [scripts/voice_pipeline.py](./scripts/voice_pipeline.py)：

1. **零门槛与进阶配音模式**：
   - **`edge-tts`（零门槛推荐）**：`--mode edgetts`，免 GPU 显存即装即用；
   - **真人录音气口紧剪（最推荐）**：`--mode human_tighten`，保留重复试念中的最后一遍满意发音，将句内停顿压至 `~95ms`、句间停顿压至 `~155ms`（起音 `70ms` / 尾音 `180ms`），可选导出词级对齐；
   - **可选云端克隆**：`--mode seed_audio`（豆包 `seed-audio-1.0`，密钥仅从环境变量 `DOUBAO_SPEECH_API_KEY` / `DOUBAO_API_KEY` 读取，严禁写盘）；
   - **可选本地克隆**：`--mode voicestudio --voice <id>`（短块 35–75 字防粘连，注意开源模型商用协议）。
2. **【强红线】亲耳听检**：生成或精修音频后，**必须用 `read_file` 亲耳听检 WAV**，绝不能仅凭转写文字放行。
3. **【必问交互闸门】听检后询问用户选哪项**：A. 直接采用现版；B. 局部单句重配；C. 仅重读瑕疵句；D. 全篇换真声重对齐。

### Step 4 · 素材清理与双版式渲染母带
详规见 [references/clip-cleanup-and-qa.md](./references/clip-cleanup-and-qa.md) 与 [references/layout-and-visuals.md](./references/layout-and-visuals.md)：
1. **素材预处理（可选）**：[scripts/prep_clips.py](./scripts/prep_clips.py) 统一剥离原声（`-an`）并输出 1080p 30fps MP4，支持裁切角落水印（`crop_vf`）、局部高斯模糊遮盖原硬字幕（`blur_rects`）及可选自定义左上角标文字（`--badge-text`）。
2. **制作前交互确认（若用户未指定）**：询问是否开启 **30fps 连续推进章节进度条**，以及放置模式：`separate_bottom`（画面外独立 `52px` 底条，**零遮挡原画面 UI 与字幕，默认推荐**）、`separate_top`、`overlay_bottom`、`overlay_top`。调整成熟版式前先出 2–3 张单帧效果图确认。
3. **执行渲染（支持 `--dry-run`）**：[scripts/render_video.py](./scripts/render_video.py) 默认按竖屏小屏优先输出 `16x9_full`（`78px` 粗描边字幕、无厚暗遮罩、左上极简裸字 HUD、居中 `96–116px` 核心数据弹窗；纯公告切 `4x3_card`），静态图走 OpenCV 亚像素防抖微推，音频 2-pass 母带至 `-11.5 ~ -12.0 LUFS` / `-1.0 dBTP`，并生成 12 帧 `inspection_sheet.jpg` 供 `read_file` 视觉验收。

### Step 5 · 多主题三比例封面生成
[scripts/make_covers.py](./scripts/make_covers.py) 支持 4 套内置配色主题（`electric_blue` / `crimson_dark` / `emerald_fresh` / `violet_tech`）及可选角标（`--spark` / `--corner-tag` 留空即自动隐藏），一次无裁切输出 `cover_16x9.jpg`、`cover_4x3.jpg`、`cover_3x4.jpg` 与 `covers_preview.jpg`。

### Step 6 · 多号隔离上传与随机间隔错峰发布
详情见 [references/multi-account-isolation.md](./references/multi-account-isolation.md)、[references/douyin-tags-and-game-handle.md](./references/douyin-tags-and-game-handle.md)、[references/dual-ratio-cover-upload.md](./references/dual-ratio-cover-upload.md)：
1. **账号隔离**：复制 [config/accounts.example.json](./config/accounts.example.json) 为 `config/accounts.json`（已 gitignore），`browser_channel: "auto"` 自动回退探测 Chrome / Edge / Playwright Chromium，扫码保活：
   ```bash
   python scripts/publisher/login_account.py --account account_1 --auto-wait
   ```
2. **草稿优先安全闸门**：默认 `--mode draft` 存草稿；仅用户明确授权后加 `--mode publish --confirm-publish` 正式发布。`enable_game_handle` 默认 `false`，游戏区创作者可按需设为 `true` 或传 `--game-handle on`（注意抖音草稿重开会清空已选游戏手柄，正式发布当次必须重挂并过三重校验）。
3. **随机错峰批发**：多条发布使用 [scripts/publisher/stagger_publish.py](./scripts/publisher/stagger_publish.py) 在相邻条数间插入随机分钟级等待。
