"""Preview or copy the repository-scoped skill pack without replacing existing work."""
import argparse
from pathlib import Path
import shutil

SOURCE = Path(__file__).resolve().parents[1] / ".agents/skills"


def inventory(path):
    entries = {}
    for item in path.rglob("*"):
        if item.is_symlink():
            raise ValueError(f"refusing symlink {item}")
        if "__pycache__" in item.parts or item.suffix == ".pyc":
            continue
        if item.is_file():
            entries[item.relative_to(path)] = item.read_bytes()
        elif not item.is_dir():
            raise ValueError(f"unexpected file type {item}")
    return entries


def install(project, apply):
    root = project.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("expected a project directory")
    dest = root / ".agents/skills"
    for folder in (dest.parent, dest):
        if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
            raise ValueError(f"unsafe destination {folder}")
    todo = []
    for entry in sorted(SOURCE.iterdir()):
        if entry.is_symlink():
            raise ValueError(f"refusing symlink {entry}")
        if not (entry / "SKILL.md").is_file():
            continue
        target = dest / entry.name
        files = inventory(entry)
        if target.is_symlink() or (target.exists() and (
                not target.is_dir() or inventory(target) != files)):
            raise ValueError(f"existing or linked destination differs: {target}")
        if target.exists():
            print("unchanged", target)
        else:
            todo.append((entry, target))
    for entry, target in todo:
        if apply:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(entry, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        print("installed" if apply else "would install", target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--apply", action="store_true")
    options = parser.parse_args()
    try:
        install(options.project, options.apply)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
