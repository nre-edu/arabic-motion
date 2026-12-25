"""Offline synthetic shot-plan regression tests."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / 'skills/arabic-motion/scripts/check_shots.py'


class Cases(unittest.TestCase):
    def setUp(self):
        shot = dict(n=1, start=0, end=1, subject='A', action='hold', continuity='same', attempts=1, unit=0)
        self.p = dict(fps=30, currency='USD', mode='local', rights='original', ceiling=0, spent=0,
                      shots=[shot, dict(shot, n=2, start=1, end=2)])

    def run_check(self, ok, raw=None):
        r = subprocess.run([sys.executable, '-I', str(TOOL)], input=raw or json.dumps(self.p).encode(),
                           capture_output=True, timeout=5)
        self.assertEqual(r.returncode, 0 if ok else 1)
        self.assertNotIn(b'private-marker', r.stdout+r.stderr)
        return r.stdout

    def test_repeat(self):
        self.assertEqual(self.run_check(True), self.run_check(True))

    def test_budget(self):
        self.p.update(mode='estimate', ceiling=45, spent=5)
        for shot in self.p['shots']:
            shot.update(unit=10, attempts=2)
        self.run_check(True)
        self.p.update(ceiling=44)
        self.run_check(False)

    def test_reject(self):
        for change in [dict(start=.9), dict(end=1.001), dict(start=float('nan')), dict(n=1),
                       dict(unit=True), dict(unit=-1), dict(attempts=21), dict(action=''),
                       dict(upload='private-marker')]:
            self.setUp()
            self.p['shots'][1].update(change)
            self.run_check(False)
        self.run_check(False, b'{"fps":1,"fps":30}')
        self.run_check(False, b' '*1048577)
        for change in [dict(rights='unknown'), dict(mode='upload'), dict(spent=1)]:
            self.setUp()
            self.p.update(change)
            self.run_check(False)


if __name__ == '__main__':
    unittest.main()
