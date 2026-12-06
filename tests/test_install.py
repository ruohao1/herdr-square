import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class InstallTest(unittest.TestCase):
    def install(self, home):
        return subprocess.run(
            [sys.executable, ROOT / "install.py"],
            env={**os.environ, "HERDR_APP_HOME": str(home)},
            capture_output=True,
            text=True,
        )

    def test_installs_square_and_can_run_twice(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder) / "Herdr home"
            for _ in range(2):
                result = self.install(home)
                self.assertEqual(result.returncode, 0, result.stderr)

            for name in (
                "layouts/square.json",
                "layouts/square.svg",
                "mods/square-prefix/main.js",
                "mods/close-tab/main.js",
                "mods/linear-preview/main.js",
                "themes/tokyonight-night.json",
                "keys.json",
                "settings.json",
            ):
                self.assertEqual((home / name).read_bytes(), (ROOT / name).read_bytes())
            self.assertFalse((home / "shared.json").exists())

    def test_reports_conflicts_before_copying_files(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder)
            keys = home / "keys.json"
            keys.write_text("custom keys", encoding="utf-8")

            result = self.install(home)

            self.assertNotEqual(result.returncode, 0)
            self.assertIn(str(keys), result.stderr)
            self.assertEqual(keys.read_text(encoding="utf-8"), "custom keys")
            self.assertFalse((home / "layouts").exists())
            self.assertFalse((home / "mods").exists())


if __name__ == "__main__":
    unittest.main()
