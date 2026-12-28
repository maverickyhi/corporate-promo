"""可选的本地依赖检查。只读，不调用外部程序。"""
import os
from pathlib import Path
from shutil import which


def main():
    root = Path(__file__).resolve().parents[1]
    if not (root / "SKILL.md").is_file():
        raise SystemExit("找不到 SKILL.md，请检查安装目录。")
    print("主技能文件已找到。文案和分镜不需要额外的视频工具。")
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    paths = [root.parent, home / "skills", Path.home() / ".agents" / "skills"]
    print("可选技能（仅检查相邻目录及用户级技能目录）")
    for name in ("hyperframes", "promo-video-maker", "video-shotcraft", "vidu-skills"):
        found = any((base / name / "SKILL.md").is_file() for base in paths)
        print(f"  {name}: {'已找到' if found else '未发现'}")
    print("可选命令（仅检查当前 PATH）")
    for cmd in ("node", "npm", "ffmpeg", "ffprobe", "hyperframes", "vidu-cli"):
        print(f"  {cmd}: {'已找到' if which(cmd) else '未发现'}")
    print("VIDU_TOKEN:", "已设置，未验证" if os.environ.get("VIDU_TOKEN") else "未设置")


if __name__ == "__main__":
    main()
