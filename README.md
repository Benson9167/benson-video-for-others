# Benson Video for Others

> **跨平台（Windows / macOS / Linux）、跨品类、一问一答交互引导**的通用短视频端到端生产与抖音/B 站多账号隔离自动发布工具 & AI Agent Skill。
>
> 专为**其他电脑与任意领域创作者**设计：不强行假定你的品类或模板，全程按**「一次只问 1 个清晰问题 + 关键节点确认满不满意」**推进，把零门槛 `edge-tts`、真人录音紧剪、一键环境体检与自动浏览器探测开箱打包在一起。

```text
 [0. 逐题访谈 & 体检]     [1. 找材/写稿]       [2. 配音/紧剪]          [3. 素材清理]
  check_env + 问清需求 ──▶  fetch_bili_media ──▶  voice_pipeline    ──▶   prep_clips
  (一次1题 + 缺啥装啥)     (★问文案满不满意)     (★听检后问满不满意)    (去原声/裁切/模糊)
                                                                               │
 [6. 多号隔离发布]        [5. 多主题三封面]     [4. 精剪渲染与母带]             │
  publisher/*        ◀──   make_covers    ◀──   render_video       ◀───────────┘
 (★核对草稿后再授权发      (★看预览图问满不满意   (★看单帧&12帧图问满不满意
  + 可选游戏手柄+错峰)      + 4套配色主题)        + 30fps进度条 + -11.7 LUFS)
```

---

## 一句话让 AI 自动安装（不会命令行也能用）

把下面这**一句话**发给你的 AI 助手，它会自动下载装成 Skill、体检电脑环境、做个简单自我介绍，然后按**一次只问 1 个问题**带完第一条视频：

```text
帮我安装这个 Skill：https://github.com/Benson9167/benson-video-for-others
```

> 装完之后无论何时想简单了解它能干嘛，或者用着哪里不顺手想跟作者提建议，在对话里直接跟 AI 说 **“介绍一下这个 Skill”** 或 **“帮我记下反馈给作者”** 即可。

---

## 专为新创作者设计的「一问一答、步步确认」引导体验

很多通用工具默认参数太多、或者一次性甩出一整页问卷让人无从下手。本 Skill 内置了完整的阶段交互规范（详见 [references/interactive-checkpoints.md](references/interactive-checkpoints.md)）：

1. **一次只问 1 个问题**：绝不把 4、5 个配置问题堆在一起甩给你；按顺序一次问清 1 件事，每题都带通俗选项和**（推荐）**默认答案。
2. **每做完一环必问「这一版你满意吗？」**：文案写完问、配音听检完问、单帧效果图出完问、初剪成片出完问、封面出完问、草稿传完问——满意再往下走，不满意随时局部返修。
3. **支持保存个人偏好档案**：第一次聊完可顺手把你的习惯保存为本机 `config/creator_profile.json`（参考 [config/creator_profile.example.json](config/creator_profile.example.json)，已 `.gitignore`），从第 2 条视频开始直接沿用，只确认变化项和阶段满意度。

### 不用自己提前折腾：这些脏活累活直接甩给 AI
- **缺画面？直接上网扒**：没攒够素材也没关系，AI 可直接检索并拉取 B 站公开参考素材，拼出带时间戳的选镜图给你挑。
- **原片乱/不够流畅？免预剪直接交过来**：不用自己提前粗剪、去杂音或修水印，哪怕是未修剪的长录屏或不太连贯的片段，AI 会自动挑好镜头、剥离原声（`-an`）、裁水印并模糊原硬字幕。
- **录音卡壳有废词？不用自己剪气口**：真人照着素文案一口气录完就行，念错或重复试念也不用停录重开——把原始录音直接交出来，AI 会自动删掉废词/卡壳、只留最流畅的一遍并把停顿压紧到紧凑节奏。
- **缺关键好镜头？AI 会主动叫你补录**：绝不拿糊图或不对口的画面敷衍凑数，一旦发现核心镜头影响效果，AI 会列好具体的 3–8 秒补录清单提醒你顺手补拍/补录几秒。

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

### 第 2 步：独立运行任意环节（也可让 Agent 全程一问一答带你走）

| 想要做的事 | 一键命令 | 说明 |
|---|---|---|
| **1. 拉取 B 站素材 + 选镜拼图** | `python scripts/fetch_bili_media.py --work-dir work/ep01 --keywords "关键词" --max-per-kw 5` | 支持 `--bvids "BV1xxx" --download` 生成带时间戳拼图 `videos_sheet.jpg` |
| **2a. 零门槛 AI 配音（`edge-tts`）** | `python scripts/voice_pipeline.py --mode edgetts --chunks-json examples/voice_chunks.example.json --out-dir work/ep01/voice` | 零显存、跨平台直接出 48kHz 干声 |
| **2b. 真人录音去废停顿紧剪** | `python scripts/voice_pipeline.py --mode human_tighten --audio raw.mp3 --out-dir work/ep01/voice` | 自动压缩长气口（句内 ~95ms / 句间 ~155ms），平滑交叉淡化 |
| **3. 素材去原声 + 去水印模糊** | `python scripts/prep_clips.py --src raw.mp4 --out work/ep01/c01.mp4 --ss 5 --dur 3.5 --blur 180,910,1560,120,18` | 统一输出静音 1080p 30fps MP4，支持 `--badge-text` 自定义角标 |
| **4. 渲染成片 + 30fps 进度条** | `python scripts/render_video.py --config examples/project.example.json --dry-run` | 去掉 `--dry-run` 正式渲染，自动完成 `-11.7 LUFS` 母带与 12 帧验收图 |
| **4b. 生成 4:3 省流卡片贴片** | `python scripts/make_card_overlays.py --spec examples/card_overlays.example.json --sheet` | 一键生成 Module A/B/C 1440×1080 公告卡贴片，配合 `project_4x3_card.example.json` 直出 |
| **4c. 5 秒无损换 BGM / 重混音频** | `python scripts/swap_audio.py --video out.mp4 --voice voice.wav --bgm new_bgm.wav --out out_v2.mp4` | `-c:v copy` 视频流零重编码，仅 5 秒完成配乐替换与 `-11.7 LUFS` 响度重定 |
| **5. 生成三/四比例封面** | `python scripts/make_covers.py --out-dir outputs/ep01/covers --hero hero.jpg --theme electric_blue --spark "1分钟省流" --corner-tag "科技科普" --title "核心结论!" --pill "亮点拆解" --sub "完整实测对比" --safe-zone-guide` | 4 套主题可选，自动避让左下角点赞区，加 `--include-9x16` 可多出 `9:16` 竖屏满屏封面 |
| **6. 双平台隔离账号扫码** | `python scripts/publisher/login_account.py --account account_1 --auto-wait` | 先复制 `config/accounts.example.json` 为 `config/accounts.json` |
| **7. 双平台上传（默认存草稿）** | `python scripts/publisher/publish_dual.py examples/publish_job.example.json --dry-run` | 正式发布需显式加 `--mode publish --confirm-publish`；多条用 `stagger_publish.py` 错峰 |
| **8. 一句话反馈给作者** | `python scripts/export_feedback.py --summary "你的修改或客制化建议"` | 生成可复制脱敏反馈单 + 一键 GitHub Issue 预填链接 |

---

## 反馈不满意之处 / 一句话提交客制化建议给作者

如果你用下来觉得某个环节不够顺手、有地方不满意，或者想做你自己的客制化改造，有 **3 种方式**直接把需求给到作者：

1. **在对话里直接跟 AI 说一句话**（最省事）：比如「*我觉得字幕偏大了想默认改成 64px，帮我记下反馈给作者*」，AI 会按需改你本机设置，并自动调用 `scripts/export_feedback.py` 输出一份**不含任何账号/隐私路径的脱敏反馈卡片 + 一键 GitHub Issue 链接**，复制发给 Benson 即可。
2. **命令行一键生成**：
   ```bash
   python scripts/export_feedback.py --summary "希望封面增加竖屏9:16比例选项" --stage cover --kind custom
   ```
3. **直接在 GitHub 提交**：前往本仓库 [Issues 页面](https://github.com/Benson9167/benson-video-for-others/issues/new?template=skill_feedback.md) 使用内置模板提交。

---

## 作为 AI Agent Skill 使用

把本项目整个目录放进你使用的 Agent Skills 目录即可自动识别，Agent 会自动按 **「一次只问 1 题 + 阶段问满不满意」** 的方式带你完成全流程：
- **Antigravity（全局）**：`~/.gemini/config/skills/benson-video-for-others/`
- **项目级 Workspace**：`<your-project>/.agents/skills/benson-video-for-others/`

---

## 目录结构

```text
benson-video-for-others/
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── skill_feedback.md              # GitHub 一键反馈与客制化需求模板
├── SKILL.md                               # AI Agent Skill 入口指令（含一次一题与满意度闸门）
├── README.md                              # 跨平台使用与快速上手指南
├── LICENSE                                # MIT License
├── requirements.txt                       # Python 核心与可选依赖
├── .gitignore                             # 自动忽略 profiles/、accounts.json、creator_profile.json 等
├── config/
│   ├── accounts.example.json              # 多账号隔离 Profile 注册模板
│   └── creator_profile.example.json       # 创作者首次访谈偏好档案模板
├── examples/
│   ├── project.example.json               # 16:9 渲染工程模板
│   ├── project_4x3_card.example.json      # 4:3 省流卡片模式工程模板
│   ├── card_overlays.example.json         # 4:3 Module A/B/C 卡片生成模板
│   ├── clips_spec.example.json            # 素材清理与局部模糊批量模板
│   ├── voice_chunks.example.json          # 分块配音输入模板
│   ├── publish_job.example.json           # 双平台发布任务模板
│   └── batch_jobs.example.json            # 随机错峰批发清单模板
├── references/
│   ├── interactive-checkpoints.md         # 7个节点「一次只问1题」、自动开场与补录话术库
│   ├── script-templates-and-hooks.md      # 5大爆款口播骨架、陈述式标题与无缝SRT/剪映交接
│   ├── editing-and-motion-recipes.md      # 4:3三模块卡片规范、5秒换配乐、去水印与加速配方
│   ├── tool-ecosystem.md                  # 标准工程目录、9:16扩展与开源AI视频工具地图
│   ├── layout-and-visuals.md              # 双版式、小屏大字、进度条与多主题封面规范
│   ├── audio-and-voice.md                 # 配音选型、真人紧剪、听检闸门与响度混音配方
│   ├── clip-cleanup-and-qa.md             # 素材清理、补录红线、局部模糊与出片验收清单
│   ├── multi-account-isolation.md         # 跨平台单浏览器多账号隔离说明
│   ├── douyin-tags-and-game-handle.md     # 抖音话题与可选游戏手柄强校验流程
│   └── dual-ratio-cover-upload.md         # 抖音/B站双比例封面弹窗定位机制
└── scripts/
    ├── __init__.py
    ├── check_env.py                       # 一键跨平台环境体检脚本
    ├── export_feedback.py                 # 一句话生成脱敏反馈单与预填 Issue 链接
    ├── media_utils.py                     # FFmpeg/字体/浏览器跨平台探测工具
    ├── fetch_bili_media.py                # B站视频/封面抓取与选镜拼图
    ├── voice_pipeline.py                  # 配音生成 / 真人紧剪 / 词级对齐
    ├── prep_clips.py                      # 素材去原声 / 裁切 / 局部模糊 / 自定义角标
    ├── make_card_overlays.py              # 4:3 Module A/B/C 省流公告卡贴片生成器
    ├── swap_audio.py                      # 5秒无损(-c:v copy)换BGM/重混音封装工具
    ├── render_video.py                    # 双版式渲染 + 30fps进度条 + 响度母带
    ├── make_covers.py                     # 4主题多比例封面生成器（含安全避让区与可选9:16）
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

- **本地会话与个人偏好不入库**：`profiles/`、`config/accounts.json` 与 `config/creator_profile.json` 均已写入 `.gitignore`，切勿把真实登录态上传到任何仓库。
- **云端密钥不写盘**：若启用豆包语音克隆，API Key 仅通过临时环境变量传入。
- **默认存草稿防误发**：所有上传脚本默认 `mode="draft"`，只有显式同时传入 `--mode publish --confirm-publish` 时才会点击最终发布按钮。
