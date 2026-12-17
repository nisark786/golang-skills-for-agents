"""Install self-contained Go skills into an existing project. Python 3.10+."""
import argparse
import json
import re
import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "skills"
TARGETS = {"codex": ".agents", "antigravity": ".agents", "claude": ".claude"}


def inventory(root):
    if root.is_symlink() or not root.is_dir():
        raise ValueError(f"Expected a real directory at {root}")
    files = {}
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink at {path}")
        if path.is_file():
            files[path.relative_to(root)] = path.read_bytes()
        elif not path.is_dir():
            raise ValueError(f"Unexpected file type at {path}")
    return files


def metadata(folder):
    if not re.fullmatch(r"go-[a-z0-9]+(-[a-z0-9]+)*", folder.name) or len(folder.name) > 64:
        raise ValueError(f"Invalid skill name {folder.name}")
    inventory(folder)
    lines = (folder / "SKILL.md").read_text(encoding="utf-8").splitlines()
    if (len(lines) < 5 or lines[:2] != ["---", f"name: {folder.name}"]
            or not lines[2].startswith("description: ") or lines[3] != "---"):
        raise ValueError(f"Invalid header in {folder}")
    description = json.loads(lines[2].removeprefix("description: "))
    if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
        raise ValueError(f"Invalid description in {folder}")
    return description


def install(project, agent="all", only=(), dry_run=False):
    root = project.resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"Expected project directory at {root}")
    folders = {p.name: p for p in SOURCE.glob("go-*")}
    chosen = sorted(set(only) or folders.keys())
    if not chosen or not set(chosen) <= folders.keys():
        raise ValueError("Choose existing skill names under skills/")
    destinations = set(TARGETS.values()) if agent == "all" else {TARGETS[agent]}
    pending = []
    for name in chosen:
        source = folders[name]
        metadata(source)
        for base in sorted(destinations):
            parent = root / base / "skills"
            for path in (parent.parent, parent):
                if path.is_symlink() or (path.exists() and not path.is_dir()):
                    raise ValueError(f"Unsafe destination {path}")
            target = parent / name
            if target.exists() or target.is_symlink():
                if inventory(target) != inventory(source):
                    raise ValueError(f"Conflict at {target}. Back up and move it before retrying.")
            else:
                pending.append((source, target))
    if not dry_run:
        for source, target in pending:
            shutil.copytree(source, target)
    return [path for _, path in pending]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--agent", choices=[*TARGETS, "all"], default="all")
    parser.add_argument("--only", nargs="+", default=(), metavar="go-NAME")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        paths = install(args.project, args.agent, args.only, args.dry_run)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    for item in paths:
        print(item)
    print("Planned" if args.dry_run else "Installed", len(paths), "skill directories")
