#!/usr/bin/env python3
"""Install the Foundry secrets scanner as a local Git pre-commit hook."""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
HOOK = b"""#!/usr/bin/env sh
scanner=.agents/scripts/pre_commit_secrets_shield.py
if command -v python3 >/dev/null 2>&1; then
    exec python3 "$scanner"
elif command -v py >/dev/null 2>&1; then
    exec py -3 "$scanner"
elif command -v python >/dev/null 2>&1; then
    exec python "$scanner"
fi
echo 'Python is required by the Foundry pre-commit hook.' >&2
exit 1
"""


def main():
    if sys.version_info < (3, 8):
        sys.exit("Python 3.8+ is required.")
    try:
        path = subprocess.check_output(
            ["git", "rev-parse", "--git-path", "hooks/pre-commit"],
            cwd=ROOT, text=True,
        ).strip()
        hook = ROOT / path
        hook.parent.mkdir(parents=True, exist_ok=True)
        try:
            with hook.open("xb") as stream:
                stream.write(HOOK)
        except FileExistsError:
            if hook.is_symlink() or not hook.is_file() or hook.read_bytes() != HOOK:
                sys.exit(f"Existing hook preserved at {hook}. Add the scanner to that hook manually.")
        hook.chmod(hook.stat().st_mode | 0o111)
        print(f"Foundry pre-commit hook ready: {hook}")
    except (OSError, subprocess.CalledProcessError) as error:
        sys.exit(f"Unable to install the pre-commit hook: {error}")


if __name__ == "__main__":
    main()
