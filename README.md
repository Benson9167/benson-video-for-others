# Benson Video for Others

> **跨平台（Windows / macOS / Linux）、跨品类**的通用短视频端到端生产与抖音/B 站多账号隔离自动发布工具 & AI Agent Skill。
>
> 专为**其他电脑与任意领域创作者**设计：零硬编码个人路径、支持 4 套封面主题与非游戏品类、一键环境体检、开箱即用的 `edge-tts` / 真人录音紧剪，以及自动探测本机浏览器（Chrome / Edge / Chromium）。

```text
 [0. 环境体检]        [1. 找材/写稿]       [2. 配音/紧剪]          [3. 素材清理]
  check_env    ──▶  fetch_bili_media  ──▶  voice_pipeline    ──▶   prep_clips
 (缺啥提示装啥)      + 素文案导出          (edge-tts/真人紧剪)     (去原声/裁切/模糊)
                                                                         │
 [6. 多号隔离发布]    [5. 多主题三封面]    [4. 精剪渲染与母带]           │
  publisher/*   ◀──   make_covers    ◀──   render_video       ◀──────────┘
 (4:3+3:4+16:9        (4套配色主题         (16:9/4:3 + 30fps进度条
  默认存草稿+错峰)      + 16:9/4:3/3:4)      + -11.7 LUFS母带)
```

---

## 3 分钟快速上手（Windows / macOS / Linux 通用）

### 第 1 步：安装依赖与环境体检

```bash
git clone https://github.com/Benson9167/benson-video-for-others.git
cd benson-video-for-others

pip install -r requirements.txt
# 首次做视频或需要浏览器自动发布时，建议顺手安装可选组件与 Playwright 内置浏览器：
pip install edge-tts yt-dlp
playwright install chromium

# 一键体检（会自动检查 Python、FFmpeg、浏览器、字体与依赖，给出当前系统的缺失项安装命令）
python scripts/check_env.py
```

> **Windows 中文输出防乱码提示**：建议运行命令时加上 `python -X utf8 ...`（macOS / Linux 直接 `python3 ...` 即可）。

### 第 2 步：独立运行任意环节（也可整套串联）

| 想要做的事 | 一键命令 | 说明 |
|---|---|---|
| **1. 拉取 B 站素材 + 选镜拼图** | `python scripts/fetch_bili_media.py --work-dir work/ep01 --keywords "关键词" --max-per-kw 5` | 支持 `--bvids "BV1xxx" --download` 生成带时间戳拼图 `videos_sheet.jpg` |
| **2a. 零门槛 AI 配音（`edge-tts`）** | `python scripts/voice_pipeline.py --mode edgetts --chunks-json examples/voice_chunks.example.json --out-dir work/ep01/voice` | 零显存、跨平台直接出 48kHz 干声 |
| **2b. 真人录音去废停顿紧剪** | `python scripts/voice_pipeline.py --mode human_tighten --audio raw.mp3 --out-dir work/ep01/voice` | 自动压缩长气口（句内 ~95ms / 句间 ~155ms），平滑交叉淡化 |
| **3. 素材去原声 + 去水印模糊** | `python scripts/prep_clips.py --src raw.mp4 --out work/ep01/c01.mp4 --ss 5 --dur 3.5 --blur 180,910,1560,120,18` | 统一输出静音 1080p 30fps MP4，支持 `--badge-text` 自定义角标 |
| **4. 渲染成片 + 30fps 进度条** | `python scripts/render_video.py --config examples/project.example.json --dry-run` | 去掉 `--dry-run` 正式渲染，自动完成 `-11.7 LUFS` 母带与 12 帧验收图 |
| **5. 生成三比例封面** | `python scripts/make_covers.py --out-dir outputs/ep01/covers --hero hero.jpg --theme electric_blue --spark "1分钟省流" --corner-tag "科技科普" --title "核心结论!" --pill "亮点拆解" --sub "完整实测对比"` | 4 套主题可选，留空 `--spark ""` / `--corner-tag ""` 自动隐藏角标 |
| **6. 双平台隔离账号扫码** | `python scripts/publisher/login_account.py --account account_1 --auto-wait` | 先复制 `config/accounts.example.json` 为 `config/accounts.json` |
| **7. 双平台上传（默认存草稿）** | `python scripts/publisher/publish_dual.py examples/publish_job.example.json --dry-run` | 正式发布需显式加 `--mode publish --confirm-publish`；多条用 `stagger_publish.py` 错峰 |

---

## 作为 AI Agent Skill 使用

把本项目整个目录放进你使用的 Agent Skills 目录即可自动识别：
- **Antigravity（全局）**：`~/.gemini/config/skills/benson-video-for-others/`
- **项目级 Workspace**：`<your-project>/.agents/skills/benson-video-for-others/`

---

## 核心特性对比与通用化设计

1. **零设备路径锁死**：
   - 自动从系统 `PATH` 或 `FFMPEG_BIN` / `FFPROBE_BIN` 发现 FFmpeg；
   - 按 Windows / macOS / Linux 自动切换字幕默认字体（`Microsoft YaHei` / `PingFang SC` / `Noto Sans CJK SC`）；
   - 浏览器开启 `browser_channel: "auto"` 时，自动按 `Chrome → Edge → Playwright Chromium` 顺序探测回退，陌生电脑不装 Chrome 也能跑封面生成和自动发布。
2. **品类无关（游戏/泛知识/测评/教程都能用）**：
   - 抖音 `游戏手柄` 挂载默认关闭（`enable_game_handle: false`），游戏类创作者可在任务单里设为 `true` 或命令行传 `--game-handle on`；
   - 封面内置 `electric_blue`（电光蓝快讯）、`crimson_dark`（暗红高燃）、`emerald_fresh`（翠绿清新教程）、`violet_tech`（紫调科技感）四套主题。
3. **完整的工程级细节保留**：
   - 静态图渲染坚持 OpenCV 亚像素浮点 `warpAffine` 缩放，彻底消除 FFmpeg `zoompan` 1px 抖动；
   - 4 模式 30fps 连续推进章节进度条（推荐 `separate_bottom` 对原画面 0% 遮挡）；
   - 抖音 + B 站双比例封面精准上传、游戏手柄红字拆分 DOM 兼容与三重同行校验、草稿重开必重挂手柄防坑、以及随机分钟级错峰批发。

---

## 目录结构

```text
benson-video-for-others/
├── SKILL.md                               # AI Agent Skill 入口指令
├── README.md                              # 跨平台使用与快速上手指南
├── LICENSE                                # MIT License
├── requirements.txt                       # Python 核心与可选依赖
├── .gitignore                             # 自动忽略 profiles/、accounts.json、媒体与日志
├── config/
│   └── accounts.example.json              # 多账号隔离 Profile 注册模板
├── examples/
│   ├── project.example.json               # 16:9 渲染工程模板
│   ├── clips_spec.example.json            # 素材清理与局部模糊批量模板
│   ├── voice_chunks.example.json          # 分块配音输入模板
│   ├── publish_job.example.json           # 双平台发布任务模板
│   └── batch_jobs.example.json            # 随机错峰批发清单模板
├── references/
│   ├── layout-and-visuals.md              # 双版式、小屏大字、进度条与多主题封面规范
│   ├── audio-and-voice.md                 # 配音选型、真人紧剪、听检闸门与响度混音配方
│   ├── clip-cleanup-and-qa.md             # 素材清理、局部模糊与出片验收清单
│   ├── multi-account-isolation.md         # 跨平台单浏览器多账号隔离说明
│   ├── douyin-tags-and-game-handle.md     # 抖音话题与可选游戏手柄强校验流程
│   └── dual-ratio-cover-upload.md         # 抖音/B站双比例封面弹窗定位机制
└── scripts/
    ├── __init__.py
    ├── check_env.py                       # 一键跨平台环境体检脚本
    ├── media_utils.py                     # FFmpeg/字体/浏览器跨平台探测工具
    ├── fetch_bili_media.py                # B站视频/封面抓取与选镜拼图
    ├── voice_pipeline.py                  # 配音生成 / 真人紧剪 / 词级对齐
    ├── prep_clips.py                      # 素材去原声 / 裁切 / 局部模糊 / 自定义角标
    ├── render_video.py                    # 双版式渲染 + 30fps进度条 + 响度母带
    ├── make_covers.py                     # 4主题三比例封面生成器
    └── publisher/
        ├── __init__.py
        ├── browser_profile.py             # 多账号独立 user_data_dir 会话管理
        ├── login_account.py               # 双平台扫码登录、巡检与快捷脚本生成
        ├── douyin_uploader.py             # 抖音上传 + 双封面 + 话题 + 可选游戏手柄
        ├── bilibili_uploader.py           # B站上传 + 双封面 + 话题搜索 + 创作声明
        ├── publish_dual.py                # 统一双平台发布入口（dry-run + 草稿保护）
        └── stagger_publish.py             # 随机分钟间隔错峰批发器
```

---

## 安全与隐私声明

- **本地会话目录与账号配置不入库**：`profiles/` 与 `config/accounts.json` 均已写入 `.gitignore`，切勿把真实浏览器登录态上传到任何仓库。
- **云端密钥不写盘**：若启用豆包语音克隆，API Key 仅通过临时环境变量传入。
- **默认存草稿防误发**：所有上传脚本默认 `mode="draft"`，只有显式同时传入 `--mode publish --confirm-publish` 时才会点击最终发布按钮。
