"""Manual Phase 0 guard; it does not determine authorization or replace review."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROTECTED = ("docs/RECONCILED_BASELINE_R1.md", "docs/IMPLEMENTATION_GATES.md",
             "reference/api/contracts/", "reference/api/schemas/")
SECRET = re.compile(rb"(?:-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|ghp_[A-Za-z0-9]{36,}|AKIA[0-9A-Z]{16})")


def inspect(paths: list[str], contents: list[bytes], verification_code: int) -> list[str]:
    """Evaluate supplied evidence without printing content or secret values."""
    failures = []
    if any(any(p == x or (x.endswith('/') and p.startswith(x)) for x in PROTECTED) for p in paths):
        failures.append("Protected paths changed: owner authorization and review required.")
    if any(p.startswith(('apps/', 'packages/', 'infra/')) and not p.endswith('/.gitkeep') for p in paths) and 'docs/PROGRESS.md' not in paths:
        failures.append("Implementation paths changed without a progress-record change.")
    if any(SECRET.search(b) for b in contents):
        failures.append("Possible credential detected; inspect privately, without printing it.")
    if verification_code != 0:
        failures.append("Mandatory verification failed or could not run.")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verification-exit', required=True, type=int,
                        help='Actual exit code from the applicable verification command')
    args = parser.parse_args()
    try:
        git = subprocess.run(['git', 'status', '--porcelain=v1', '-z', '--untracked-files=all'], cwd=ROOT,
                             check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=15)
        entries = git.stdout.split(b'\0'); paths = []; i = 0
        while i < len(entries):
            entry = entries[i]; i += 1
            if not entry:
                continue
            status = entry[:2]
            paths.append(entry[3:].decode('utf-8', 'surrogateescape').replace('\\', '/'))
            if b'R' in status or b'C' in status:
                if i >= len(entries) or not entries[i]:
                    raise ValueError('incomplete rename status')
                paths.append(entries[i].decode('utf-8', 'surrogateescape').replace('\\', '/')); i += 1
        contents = []
        for name in paths:
            path = ROOT / name
            if path.is_symlink():
                raise ValueError('changed symlink requires manual review')
            if path.is_file():
                if path.stat().st_size > 1024 * 1024:
                    raise ValueError('changed file over 1 MiB requires manual review')
                contents.append(path.read_bytes())
        failures = inspect(paths, contents, args.verification_exit)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f'FAIL: guard could not inspect changed files: {type(exc).__name__}', file=sys.stderr)
        return 2
    if failures:
        for failure in failures:
            print('REVIEW:', failure)
        return 1
    print('PASS: no configured indicators found; this is not an authorization or secret-scan guarantee.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
