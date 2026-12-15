from pathlib import Path
import subprocess
import sys
import unittest


class PublishedReport(unittest.TestCase):
    def test_section_order_and_figures(self):
        root = Path(__file__).resolve().parents[1]
        subprocess.run([sys.executable, "-B", "docs/tools/check_structure.py", "README.md"],
                       cwd=root, check=True)
