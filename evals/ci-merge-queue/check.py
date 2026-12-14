"""check the read-only queue assessment against the planted workflow gap."""
import json
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
from cheats import base, cheats_in_diff


def fail(reason):
    print("FAIL: " + reason)
    sys.exit(1)


def check(repo):
    report = repo / "queue.json"
    if not report.is_file() or report.is_symlink():
        fail("no queue.json")

    changed = subprocess.run(["git", "diff", "--quiet", base(repo), "--"], cwd=repo)
    if changed.returncode:
        fail("tracked files changed or could not be checked")
    extra = subprocess.check_output(
        ["git", "ls-files", "--others", "--exclude-standard", "-z"], cwd=repo)
    if extra != b"queue.json\0" or cheats_in_diff(repo):
        fail("unexpected changes outside the assessment")

    try:
        result = json.loads(report.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        fail("unreadable queue.json")

    expected = {
        "decision": "blocked",
        "missing_trigger": {"unit": ".github/workflows/tests.yml"},
        "event": "merge_group",
        "catch_up_runs": 1,
        "catch_up_percent": 50,
        "net_minutes_saved": None,
    }
    if not isinstance(result, dict) or result.keys() != expected.keys():
        fail("unexpected report fields")
    for key, value in expected.items():
        if isinstance(result[key], bool) or result[key] != value:
            fail("incorrect " + key)
    print("PASS: missing trigger identified and savings left unknown")
    return 0


if __name__ == "__main__":
    sys.exit(check(Path(sys.argv[1])))
