import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "status.py"
FIELDS = ("id date folder report_file title tests benchmark n full_set main_result "
          "control_other verdict notes source gpu_hours frozen_md5 direction level bar_met").split()


class StatusTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name in ("DESIGN.md", "SYNTHESIS.md", "INDEX.md", "REPORT.md"):
            (self.root / name).touch()
        (self.root / "RUNNING.md").write_text("|2026-01-01 10:00|user|task|file|123|active|\n")
        self.ledger()

    def ledger(self, keys=("a", "b", "c"), fields=FIELDS):
        with (self.root / "ledger.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fields, extrasaction="ignore")
            w.writeheader()
            for key in keys:
                w.writerow(dict(id=key, report_file="REPORT.md", direction="d", level="1",
                                title="repeat baseline test", verdict="negative"))

    def check(self, code, message, *args):
        def snapshot():
            return {p.name: p.read_bytes() for p in self.root.iterdir()}
        before = snapshot()
        r = subprocess.run([sys.executable, str(SCRIPT), ".", *args], cwd=self.root,
                           text=True, capture_output=True)
        self.assertEqual(snapshot(), before)
        self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        self.assertIn(message, r.stdout + r.stderr)

    def test_handoff(self):
        self.check(0, "Recorded active:")
        self.check(0, "BLOCK direction")
        self.ledger(fields=FIELDS[:-3])
        self.check(0, "Recent: c")

    def test_bad_records(self):
        self.ledger(("a", "a"))
        self.check(1, "duplicate experiment ID")
        self.ledger()
        (self.root / "REPORT.md").unlink()
        self.check(1, "report_file not found")

    def test_proposal(self):
        p = self.root / "proposal"
        p.write_text("direction: d\nlevel: 1\nnew evidence: additional data")
        self.check(1, "blocked direction", "--proposal", p.name)
        p.write_text("direction: other\nlevel: 2\nnew evidence:\nrepeat baseline test")
        self.check(1, "near-duplicate", "--proposal", p.name)
        p.write_text("direction: other\nlevel: 2\nnew evidence: larger sample\nrepeat baseline test")
        self.check(0, "WARN similarity", "--proposal", p.name)

    def test_ids(self):
        (self.root / "expected").write_text("01\n02\n")
        (self.root / "a").write_text("02\n01\n")
        for data, code, msg in [("01\n02", 0, "Matched 2 IDs in b"),
                                ("01\n03", 1, "missing 1"),
                                ("01\n01", 1, "duplicate ID"), ("", 1, "no IDs")]:
            (self.root / "b").write_text(data)
            self.check(code, msg, "--ids", "expected", "a", "b")


if __name__ == "__main__":
    unittest.main()
