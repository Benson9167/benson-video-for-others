"""
One-Sentence Skill Feedback & Customization Exporter for `benson-video-for-others`.

Turns a creator's single-sentence complaint or customization request into:
  1) A privacy-safe, desensitized Markdown feedback card (saved under feedback/ unless --no-save)
  2) A ready-to-copy plain text message for sending directly to the Skill author (Benson)
  3) A pre-filled GitHub Issue URL (https://github.com/Benson9167/benson-video-for-others/issues/new?...)

Pure Python stdlib (zero extra dependencies). Never includes local paths, account names, or cookies.
"""
import argparse
import datetime
import os
import platform
import sys
import urllib.parse

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

KIND_LABELS = {
    "improve": "体验改进 / 不满意反馈",
    "custom": "客制化功能 / 新需求",
    "bug": "报错 / 异常排查",
}

STAGE_LABELS = {
    "onboarding": "Step 0 · 首次访谈与环境体检",
    "script": "Step 1 · 素材搜集与文案",
    "voice": "Step 2 · 配音与气口紧剪",
    "render": "Step 3 · 画面版式与渲染混音",
    "cover": "Step 4 · 三比例封面制作",
    "publish": "Step 5 · 多号隔离与自动发布",
    "general": "整体流程 / 通用体验",
}


def build_feedback_card(summary, kind="improve", stage="general", details="", local_change=""):
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}"
    os_family = platform.system()
    kind_cn = KIND_LABELS.get(kind, kind)
    stage_cn = STAGE_LABELS.get(stage, stage)

    lines = [
        "### [Benson Video for Others] Skill 反馈与客制化需求单",
        f"- **反馈类型**：{kind_cn} (`{kind}`)",
        f"- **涉及环节**：{stage_cn} (`{stage}`)",
        f"- **运行环境**：{os_family} | Python {py_ver} | {now_str}",
        "",
        "#### 一句话核心诉求 / 不满意点",
        f"> {summary.strip()}",
    ]
    if details and details.strip():
        lines += ["", "#### 期望效果 / 补充说明", details.strip()]
    if local_change and local_change.strip():
        lines += ["", "#### 本机已先行客制化调整", local_change.strip()]
    lines += [
        "",
        "---",
        "*隐私声明：本反馈单由 `scripts/export_feedback.py` 自动脱敏生成，不含本地路径、账号信息或登录会话。*",
    ]
    return "\n".join(lines) + "\n"


def build_issue_url(repo, summary, body_md, kind="improve", stage="general"):
    short_sum = summary.strip().replace("\n", " ")[:60]
    title = f"[{kind}][{stage}] {short_sum}"
    # Keep URL within safe browser length (~3800 chars)
    safe_body = body_md[:2400]
    params = urllib.parse.urlencode({"title": title, "body": safe_body})
    return f"https://github.com/{repo}/issues/new?{params}"


def main():
    ap = argparse.ArgumentParser(description="Export desensitized one-sentence Skill feedback for Benson")
    ap.add_argument("--summary", required=True, help="One-sentence feedback, complaint, or customization request")
    ap.add_argument("--kind", default="improve", choices=sorted(KIND_LABELS.keys()), help="Feedback category")
    ap.add_argument("--stage", default="general", choices=sorted(STAGE_LABELS.keys()), help="Workflow stage")
    ap.add_argument("--details", default="", help="Optional expected behavior or extra context")
    ap.add_argument("--local-change", default="", help="Optional note on local creator_profile.json customization")
    ap.add_argument("--out-dir", default="feedback", help="Directory to save feedback markdown file")
    ap.add_argument("--repo", default="Benson9167/benson-video-for-others", help="Target GitHub repo owner/name")
    ap.add_argument("--no-save", action="store_true", help="Print output only without writing local markdown file")
    args = ap.parse_args()

    card = build_feedback_card(
        summary=args.summary,
        kind=args.kind,
        stage=args.stage,
        details=args.details,
        local_change=args.local_change,
    )
    issue_url = build_issue_url(args.repo, args.summary, card, kind=args.kind, stage=args.stage)

    saved_path = None
    if not args.no_save:
        os.makedirs(args.out_dir, exist_ok=True)
        stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        saved_path = os.path.join(args.out_dir, f"{stamp}_skill_feedback.md")
        with open(saved_path, "w", encoding="utf-8") as f:
            f.write(card)

    print("=== 可直接复制发给作者 Benson 的反馈内容 ===")
    print(card.strip())
    print("\n=== 一键提交到 GitHub Issues 链接（已自动填好标题和正文）===")
    print(issue_url)
    if saved_path:
        print(f"\n[已保存到本地] {os.path.abspath(saved_path)}")


if __name__ == "__main__":
    main()
