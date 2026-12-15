import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from assets import matches


class PublishedAssets(unittest.TestCase):
    def test_digest_alone_does_not_prove_asset_health(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "site.sha256").write_bytes(b"same")
            (root / "assets").mkdir()
            (root / "assets/app.js").write_bytes(b"expected")
            live = {"site.sha256": b"same", "assets/app.js": b"expected"}

            def read(path, limit):
                if path not in live:
                    raise FileNotFoundError(path)
                return live[path]

            self.assertTrue(matches(root, read))
            live["assets/app.js"] = b"corrupt"
            self.assertFalse(matches(root, read))
            del live["assets/app.js"]
            self.assertFalse(matches(root, read))
