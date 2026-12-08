import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parent.parent


class RepoStructureTests(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        required = [
            "README.md",
            "LICENSE",
            "config/default.toml",
            "docker/Dockerfile",
            "docker/compose.yaml",
            ".github/workflows/ci.yml",
            "docs/assets/livive-banner.png",
        ]
        for rel in required:
            with self.subTest(path=rel):
                self.assertTrue((ROOT / rel).is_file(), f"Missing {rel}")

    def test_default_config_present_and_populated(self) -> None:
        text = (ROOT / "config/default.toml").read_text(encoding="utf-8")
        self.assertIn('name = "app-livive-net"', text)
        self.assertIn("lockstep = true", text)

    def test_readme_has_banner_and_badge(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("docs/assets/livive-banner.png", readme)
        self.assertIn("https://www.livive.net/", readme)
        self.assertIn("https://getaiatlas.com/api/badge/jpeckenpaugh/app-livive-net", readme)


if __name__ == "__main__":
    unittest.main(verbosity=2)
