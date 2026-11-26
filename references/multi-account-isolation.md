# 跨平台单浏览器多账号隔离架构（`scripts/publisher/browser_profile.py` & `login_account.py`）

## 1. 核心隔离原理

本方案**不使用跨进程注入登录态或人工搬运敏感凭证**，而是让每个发布账号独占一个物理隔离的浏览器 `user_data_dir`：

```text
profiles/
├── account_1/   # 账号 1 的本地缓存、IndexedDB、登录态、窗口偏好
├── account_2/   # 账号 2 的本地缓存、IndexedDB、登录态、窗口偏好
└── account_3/   # 账号 3 ...
```

### 跨设备浏览器自动探测（`browser_channel: "auto"`）
- Windows / macOS / Linux 不同机器安装的浏览器各不相同；
- 当 `config/accounts.json` 设置 `"browser_channel": "auto"`（默认）时，脚本按以下顺序自动探测并启动：
  1. 本机系统 **Google Chrome**（优先，最接近日常真浏览器环境）；
  2. 本机系统 **Microsoft Edge**（Windows 几乎免装自带）；
  3. Playwright 内置 **Chromium**（`playwright install chromium`）。
- 若需锁定某一款浏览器，可显式改为 `"chrome"`、`"msedge"` 或 `"chromium"`。

### 稳定性参数
- 启用 `--disable-blink-features=AutomationControlled`、`ignore_default_args=["--enable-automation"]`，隐藏 `navigator.webdriver`；
- 统一 `locale="zh-CN"`、`timezone_id="Asia/Shanghai"`、`viewport={"width": 1440, "height": 900}`，确保多平台上传弹窗坐标与 DOM 行为跨设备一致。

## 2. 扩号与扫码步骤

1. 复制 `config/accounts.example.json` 为 `config/accounts.json`（已在 `.gitignore` 屏蔽），在 `accounts` 中登记每个账号的独立 `profile_dir`（建议使用相对路径 `profiles/<account_name>`）。
2. 执行扫码脚本一次性登录双平台：
   ```bash
   python scripts/publisher/login_account.py --account account_1 --auto-wait
   ```
   - 抖音扫码通过后自动切到 B 站标签页，全部登录后等待 4 秒刷盘保存持久会话。
3. 如需生成双击/命令行独立扫码快捷方式（Windows `.cmd` 或 macOS/Linux `.sh`）：
   ```bash
   python scripts/publisher/login_account.py --account account_1 --generate-launcher launch_account_1.cmd
   ```
4. 后续自动发布前可用 `--check-only` 快速巡检是否掉线。

## 3. 并发锁与隐私纪律

- **同账号单实例**：同一个 `user_data_dir` 同一时间只能被一个浏览器进程打开；运行自动化前若手动打开过该账号独立窗口，请先关闭。
- **严禁入库**：`profiles/` 与 `config/accounts.json` 均已加入 `.gitignore`，切勿提交到公开仓库。
