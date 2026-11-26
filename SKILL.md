---
name: benson-video-for-others
description: >-
  Universal, cross-platform (Windows / macOS / Linux), interactive-first short-video production
  and multi-account isolated Douyin/Bilibili auto-publishing workflow ("Benson Video for Others").
  Designed for external creators without pre-locked defaults: guides users ONE question at a time
  with recommended defaults, asks for satisfaction at every milestone (script, voice, frame mockup,
  final cut, 3-ratio covers, platform drafts), and covers environment checks, Bilibili media fetch,
  edge-tts / human pause tightening + mandatory ear-check QA, clip cleanup, 16:9 / 4:3 rendering
  with 30fps chapter bars and -11.5 to -12.0 LUFS mastering, multi-theme covers, and isolated
  Chrome/Chromium publishing with optional Douyin game handle attachment and staggered batching.
---

# Benson Video for Others (`benson-video-for-others`)

面向**任何设备（Windows / macOS / Linux）与任何领域创作者**的一站式短视频制作与抖音/B 站多账号隔离自动发布工作流。

---

## 首次安装 / 被问到“这是什么”时的自动开场（极简一句即装即用）

当用户用极简的一句话请你安装本 Skill（例如：`帮我安装这个 Skill：https://github.com/Benson9167/benson-video-for-others`，若未装 `git` 则自动下载 ZIP 解压到全局 skills 目录），或在安装后问“这个能干嘛 / 怎么用”时，**必须按以下 3 步开场**：

1. **先体检环境**：立刻运行 `python scripts/check_env.py`，直接告诉用户当前环境是否就绪、缺啥怎么一键补装。
2. **用大白话做 30 秒自我介绍**（不必让用户事先看长文档）：
   - **能做全流程**：支持找素材、写口播稿、配音/真人录音精修、4:3/16:9 渲染加 30fps 进度条、避让点赞区的多比例封面，以及抖音/B 站多号隔离上传（默认先存草稿防误发）；
   - **帮用户省掉脏活累活**：手头缺画面能去网上扒公开素材，长录屏/不太流畅的毛坯原片不用自己预剪直接交过来，真人录音也不用自己剪废词和气口；
   - **随时把控质量与提建议**：缺高清对口镜头或问题语音时我会主动列清单请他补录；用着哪里不顺手或想加自定义功能，随时跟我说一句 **“帮我记下反馈给作者”**，就能直接吐出脱敏反馈单与提交链接发给作者。
3. **直接进入引导**：介绍完立刻从 **Checkpoint 0** 开始，**一次只问 1 个问题**带他跑第一条视频。

---

## 第一协作铁律：一次只问 1 个问题 + 阶段确认满不满意 + 主动叫补录

其他创作者不像原作者那样已经写死了游戏品类、画幅偏好或平台约束。**每次执行都必须遵守以下 4 条规则（完整话术库见 [references/interactive-checkpoints.md](./references/interactive-checkpoints.md)）**：

1. **一次只问 1 个问题（严禁一次甩出一堆问题）**：
   - 哪怕同一阶段有多个待定项，也必须**按顺序一次只问 1 个最关键的问题**；等用户答完，再接着问下一个。
   - **绝不允许**在一个回复里列出 4、5 个待答问题让用户逐条填空。
2. **每题附带「推荐默认值」**：用通俗中文给出选项并在稳妥项标注 `（推荐）`，让用户回“默认 / 1 / 行”就能继续。
3. **关键里程碑必问「这一版你满意吗？」**：每完成一个阶段产出（文案、配音、单帧效果图、成片、三比例封面、后台草稿），**必须停下来单独询问用户是否满意、要不要微调**，满意再进下一步。
4. **首单访谈偏好存本地**：若项目内尚无 `config/creator_profile.json`（见模板 [config/creator_profile.example.json](./config/creator_profile.example.json)，已 gitignore），逐题问完基础偏好后询问是否保存本地，后续直接沿用已知项、只问变化项与阶段满意度。
5. **主动说明你能帮他省掉的脏活累活（降低创作者心理门槛）**：在开场或对应环节顺手用大白话告诉创作者以下核心能力，让他不用自己提前折腾：
   - **能上网扒公开参考素材**：手头画面不够时，你可以直接去网上（如 B 站）检索并下载公开参考素材、自动生成带时间戳选镜图；
   - **原片不用自己提前剪得太细**：就算录屏很长、中间卡顿不够流畅或带着原声/水印/原字幕，直接把原始视频交给你即可——你会自动挑顺畅片段、剥离原声、裁水印并用局部模糊清理硬字幕；
   - **真人录音不用自己剪废词和气口**：创作者照素文案直接录就行，念错、卡壳、喘气或同一句重复试念都不用停录——把原始长录音直接交给你，你会自动识别并只保留最流畅的一遍、剪净废词和长停顿，把气口收紧到紧凑短视频节奏；
   - **后期和双平台分发全接管**：自动混音到 `-11.5 ~ -12.0 LUFS`、做多比例封面、多号隔离上传并默认先存草稿。
6. **宁缺毋滥，该叫用户补录的素材/音频一定要主动叫他补录（防成片质量打折）**：
   - **画面补录**：虽然能上网扒公开素材也能清理毛坯原片，但**绝不为了省事把糊图、掉帧卡顿、去不净的正中大水印、或“声音和画面根本对不上”的镜头硬塞进成片**；发现关键镜头质量不达标时，主动列一份精简的 **3–8 秒画面补录清单**（写明哪一句缺什么画面、补录后成片好在哪里），先请用户补录或确认替代方案；
   - **音频补录**：亲耳听检发现明显错读、机械僵硬或情绪断层时，同样不糊弄放行，主动列出精准到句子的补录清单请用户重念那 1–2 句。

---

## 6 步交互式标准流程

### Step 0 · 逐题上手访谈 + 环境体检
1. 若本地无 `config/creator_profile.json`，按 [references/interactive-checkpoints.md](./references/interactive-checkpoints.md) 的 **Checkpoint 0** 顺序**每次只问 1 题**：
   - Q0.1 走完整一条龙还是单步处理 → Q0.2 内容领域与禁忌词 → Q0.3 发布平台（抖音/B站/双平台）→ Q0.4 单号还是多号隔离 →（仅游戏+抖音时问）Q0.5 是否需要挂载抖音「游戏手柄」→ Q0.6 是否保存本地档案。
2. 首次在新电脑跑时，先执行一键体检：
   ```bash
   python scripts/check_env.py
   ```
   缺什么直接按终端输出的当前系统命令提示安装。标准单期工程目录与可选开源扩展工具地图见 [references/tool-ecosystem.md](./references/tool-ecosystem.md)。

### Step 1 · 素材确认、补录把关与文案满意度闸门
1. **单独问素材来源**：手头已有录屏/素材，还是需要用 [scripts/fetch_bili_media.py](./scripts/fetch_bili_media.py) 从 B 站检索公开参考片段并生成 `sheets/videos_sheet.jpg`？（发现关键镜头仍缺清晰对口画面时，主动给出 **3–8 秒补录清单**）
2. 参照 [references/script-templates-and-hooks.md](./references/script-templates-and-hooks.md) 的 **5 大爆款文案骨架与陈述式标题规范**，写出 **45–65 秒**口播稿与纯净 **素文案**（`voice_script_plain.txt`，按标点断行、顿号不断行、去括号标题）。
3. **【满意度闸门】**：展示完整口播稿，**单独询问**：「这一版文案的开头钩子、节奏和口径你满意吗？有没有想改、想删或补充的地方？」

### Step 2 · 配音选择 + 亲耳听检 + 4 选 1 满意度闸门
详规见 [references/audio-and-voice.md](./references/audio-and-voice.md) 与 [references/script-templates-and-hooks.md](./references/script-templates-and-hooks.md)（无缝 SRT 与剪映交接），工具见 [scripts/voice_pipeline.py](./scripts/voice_pipeline.py)：
1. **逐题问清**：先问配音方式（推荐零门槛 `edge-tts` / 真人录音 `human_tighten` 紧剪 / 可选豆包 `seed_audio` 仅走环境变量密钥 / 可选本地 `voicestudio`）→ 再问 BGM 风格（轻快纯音乐 / 科技 / 高燃 / 无 BGM / 本地音频）。
2. **【强红线】亲耳听检**：生成或精修 WAV 后，**必须用 `read_file` 亲耳逐段听检**，严禁只凭转写文字放行；听出严重瑕疵句时主动列出重读补录清单。
3. **【满意度闸门】**：汇报真实听感，**单独询问**是否满意（A. 满意进剪辑 / B. 局部重配瑕疵句 / C. 列重读清单补录 / D. 整篇换真声）。

### Step 3 · 版式询问 + 单帧效果图 + 素材清理与渲染母带
详规见 [references/layout-and-visuals.md](./references/layout-and-visuals.md)、[references/editing-and-motion-recipes.md](./references/editing-and-motion-recipes.md) 与 [references/clip-cleanup-and-qa.md](./references/clip-cleanup-and-qa.md)：
1. **逐题问清渲染偏好（未保存时）**：先问版式（推荐 `16x9_full` 移动小屏大字 / `4x3_card` 省流公告卡，卡片可用 [scripts/make_card_overlays.py](./scripts/make_card_overlays.py) + [examples/project_4x3_card.example.json](./examples/project_4x3_card.example.json) 生成三模块贴片）→ 再问是否加 30fps 连续进度条及位置（推荐画面外独立底条 `separate_bottom`，0% 遮挡原画面）。
2. **首次/改版单帧效果图闸门**：先出 2–3 张单帧效果图，**单独询问**满意哪一版或需要微调哪处再全片渲染。
3. **素材清理（按需）**：用 [scripts/prep_clips.py](./scripts/prep_clips.py) 剥离原声（`-an`）、裁切角落水印或模糊第三方硬字幕（支持 `--badge-text` 自定义角标）；若某镜怎么修都糊或错位，宁可提示用户补录 3–5 秒也不硬上糊片。
4. **执行渲染 & 成片满意度闸门**：
   ```bash
   python scripts/render_video.py --config path/to/project.json --dry-run
   python scripts/render_video.py --config path/to/project.json
   ```
   若渲染后**只想换 BGM 或微调配乐音量**，直接用 [scripts/swap_audio.py](./scripts/swap_audio.py) 走 `-c:v copy` **5 秒无损直封**（无需重编码画面）。用 `read_file` 核验 12 帧 `inspection_sheet.jpg` 与实测响度（`-11.5 ~ -12.0 LUFS` / `-1.0 dBTP`）后，**单独询问**：「这一版成片画面、字幕节奏和声音整体你满意吗？有没有想换镜头或微调的地方？」

### Step 4 · 多主题多比例封面与预览满意度闸门
工具见 [scripts/make_covers.py](./scripts/make_covers.py)：
1. **单独询问封面主题与角标**：选 `electric_blue` / `crimson_dark` / `emerald_fresh` / `violet_tech`，以及是否显示左上贴纸和右上标签（留空即隐藏）；封面大字优先使用陈述式标题，需额外出 `9:16` 竖屏满屏封面时加 `--include-9x16`。
2. 一次无裁切生成 `cover_16x9.jpg`、`cover_4x3.jpg`、`cover_3x4.jpg`（及可选 `cover_9x16.jpg`）与 `covers_preview.jpg`，自己先用 `read_file` 检查一遍（确认左下角点赞/播放与右下角时长避让区零遮挡）再给用户看。
3. **【满意度闸门】**：**单独询问**：「这版多比例封面（尤其是 3:4 竖封构图位置）和主标文案你满意吗？」

### Step 5 · 多号隔离上传与随机错峰发布授权
详规见 [references/multi-account-isolation.md](./references/multi-account-isolation.md)、[references/douyin-tags-and-game-handle.md](./references/douyin-tags-and-game-handle.md)、[references/dual-ratio-cover-upload.md](./references/dual-ratio-cover-upload.md)：
1. 复制 [config/accounts.example.json](./config/accounts.example.json) 为 `config/accounts.json`（`browser_channel: "auto"` 自动探测 Chrome / Edge / Playwright Chromium），扫码一次持久保活：
   ```bash
   python scripts/publisher/login_account.py --account account_1 --auto-wait
   ```
2. **逐题确认发布细节**：先确认目标账号、平台与标题/简介/话题（如有游戏手柄需求，单独确认游戏全称并提示草稿重开必重挂）→ 再问先存草稿复核（推荐）还是直接发布。
3. 默认 `--mode draft` 传完草稿并截取核验图后，**单独询问**：「草稿和截屏核对满意吗？回复明确授权后我再执行正式发布（多条支持 [stagger_publish.py](./scripts/publisher/stagger_publish.py) 随机分钟错峰）。」

### Step 6 · Skill 体验复盘与「一句话反馈给作者」出口
- **完工轻问 1 题**：跑完一条视频后，按 [references/interactive-checkpoints.md](./references/interactive-checkpoints.md) 的 **Checkpoint 7** 单独轻问一句：「对这套 Skill 本身的流程或默认效果，有没有觉得不够顺手、想客制化改的地方？」
- **随时一句话触发**：无论在哪个阶段，只要用户用**一句话**提出对 Skill 的不满或客制化改造建议，立刻运行 [scripts/export_feedback.py](./scripts/export_feedback.py)（自动脱敏，绝不带本地路径、账号或登录态），把**可直接复制发给作者 Benson 的标准反馈卡片 + 一键预填 GitHub Issue 链接**直接给到用户，并按需同步更新他本机的 `config/creator_profile.json`。
