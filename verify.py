"""One-command verification of the released summaries and reference output."""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
with (root / "verification.log").open("w", encoding="utf-8") as log:
    try:
        p = subprocess.run([sys.executable, "reproduce.py"], cwd=root,
                           capture_output=True, text=True, check=False)
        log.write(p.stdout + p.stderr)
        if p.returncode:
            raise RuntimeError(p.stderr.strip())
        if p.stdout != (root / "results.txt").read_text(encoding="utf-8"):
            raise RuntimeError("output differs from results.txt")
    except Exception as exc:
        print("STOP:", exc, file=log)
        sys.exit(f"STOP: {exc}")
    print("PASS", file=log)
    print("PASS")
