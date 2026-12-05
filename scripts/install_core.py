#!/usr/bin/env python3
"""Install selected Foundry skills in a project, or preview the changes."""

import argparse
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import shutil
import tempfile

SOURCE = Path(__file__).resolve().parents[1] / ".agents" / "skills"
CORE = (
    "metodo-fundido",
    "spec-driven-development",
    "incremental-implementation",
    "progressive-agent-memory",
    "git-workflow-and-versioning",
    "handoff-review",
)
TARGETS = {
    "codex": Path(".agents/skills"),
    "claude-code": Path(".claude/skills"),
}
RECEIPT = ".foundry-install.json"
LOCK = ".foundry-install.lock"
CACHE = shutil.ignore_patterns("__pycache__", "*.pyc")


@dataclass
class Entry:
    source: Path
    target: Path
    action: str
    digest: str
    reason: str = ""


def snapshot(directory, source=False):
    """Hash paths, contents and empty directories without following links."""
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError(f"Expected a regular skill directory: {directory}")

    entries = {}

    def scan(folder):
        children = list(folder.iterdir())
        ignored = CACHE(folder, [path.name for path in children]) if source else set()
        for path in children:
            if path.name in ignored:
                continue
            relative = path.relative_to(directory).as_posix()
            if path.is_symlink():
                raise ValueError(f"Symbolic link in skill package: {path}")
            if relative == RECEIPT:
                if source or not path.is_file():
                    raise ValueError(f"Invalid reserved file: {path}")
                continue
            if path.is_dir():
                entries[relative] = None
                scan(path)
            elif path.is_file():
                entries[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
            else:
                raise ValueError(f"Unsupported file in skill package: {path}")

    scan(directory)
    return hashlib.sha256(json.dumps(entries, sort_keys=True).encode("utf-8")).hexdigest()


def inspect(source, target):
    digest = snapshot(source, source=True)
    if not target.exists() and not target.is_symlink():
        return Entry(source, target, "install", digest)

    try:
        current = snapshot(target)
        receipt_path = target / RECEIPT
        if receipt_path.exists():
            saved = json.loads(receipt_path.read_text(encoding="utf-8"))
            expected = {"version": 1, "skill": target.name, "digest": current}
            if saved != expected:
                return Entry(source, target, "conflict", digest, "installed package or receipt changed")
            return Entry(source, target, "unchanged" if current == digest else "update", digest)
        if current == digest:
            return Entry(source, target, "unchanged", digest, "identical unmanaged package")
    except (ValueError, OSError) as error:
        return Entry(source, target, "conflict", digest, str(error))
    return Entry(source, target, "conflict", digest, "different unmanaged package")


def apply_entry(entry):
    """Stage a complete package before replacing a previously managed copy."""
    temporary = Path(tempfile.mkdtemp(prefix=".foundry-", dir=entry.target.parent))
    replacement = temporary / "replacement"
    backup = temporary / "backup"
    try:
        shutil.copytree(entry.source, replacement, ignore=CACHE)
        if snapshot(replacement) != entry.digest or inspect(entry.source, entry.target) != entry:
            raise ValueError(f"Skill changed during installation: {entry.target}")
        receipt = {"version": 1, "skill": entry.target.name, "digest": entry.digest}
        (replacement / RECEIPT).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        if entry.action == "update":
            entry.target.rename(backup)
        try:
            replacement.rename(entry.target)
        except OSError:
            if backup.exists():
                try:
                    backup.rename(entry.target)
                except OSError as error:
                    raise OSError(f"Previous skill is preserved at {backup}: {error}") from error
            raise
        if backup.exists():
            shutil.rmtree(backup)
    finally:
        if not backup.exists():
            shutil.rmtree(temporary)


def install(destination, names, dry_run):
    for directory in (destination, *destination.parents):
        if (directory.exists() or directory.is_symlink()) and not directory.is_dir():
            raise ValueError(f"Install path is not a directory: {directory}")
    destination = destination.resolve()
    sources = [SOURCE / name for name in names]
    for source in sources:
        if source.resolve() in (destination, *destination.parents):
            raise ValueError(f"Install path is inside the source package: {source}")
    entries = [inspect(source, destination / source.name) for source in sources]
    for entry in entries:
        reason = f" ({entry.reason})" if entry.reason else ""
        print(f"{entry.action}: {entry.target}{reason}")
    if any(entry.action == "conflict" for entry in entries):
        raise ValueError("Conflicts found. Existing skills were preserved.")
    if dry_run:
        print("Dry run: no changes written.")
        return

    pending = [entry for entry in entries if entry.action != "unchanged"]
    if pending:
        destination.mkdir(parents=True, exist_ok=True)
        lock = destination / LOCK
        try:
            lock.mkdir()
        except FileExistsError:
            raise ValueError(f"Installation already in progress or interrupted: {lock}") from None
        try:
            if [inspect(entry.source, entry.target) for entry in entries] != entries:
                raise ValueError("The installation plan changed. Run the installer again.")
            for entry in pending:
                apply_entry(entry)
        finally:
            lock.rmdir()

    installed = sum(entry.action == "install" for entry in pending)
    print(f"Foundry: {installed} installed, {len(pending) - installed} updated, "
          f"{len(entries) - len(pending)} already present.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    destination = parser.add_mutually_exclusive_group(required=True)
    destination.add_argument("--target", choices=TARGETS, help="Use the agent's project-relative skills directory")
    destination.add_argument("--skills-dir", type=Path, help="Use an explicit destination for another agent")
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="Existing project root (default: current directory)")
    available = sorted(path.parent.name for path in SOURCE.glob("*/SKILL.md"))
    parser.add_argument("--skill", action="append", choices=available,
                        help="Select a catalog skill, repeat for more (default: six core skills)")
    parser.add_argument("--dry-run", action="store_true", help="Show the plan without creating or changing files")
    args = parser.parse_args()

    project = args.project.resolve()
    if not project.is_dir():
        parser.error(f"Project directory does not exist: {project}")
    selected = tuple(dict.fromkeys(args.skill)) if args.skill else CORE
    missing = set(selected) - set(available)
    if missing:
        parser.error(f"Source skills not found: {', '.join(sorted(missing))}")

    path = args.skills_dir if args.skills_dir is not None else TARGETS[args.target]
    try:
        install(project / path, selected, args.dry_run)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
