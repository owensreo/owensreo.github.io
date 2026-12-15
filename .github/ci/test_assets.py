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

    def test_scheduled_recovery_checks_visitor_route_even_with_matching_digest(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "site.sha256").write_bytes(b"same")
            (root / "123").mkdir()
            page = b"<html>new</html>"
            (root / "123/index.html").write_bytes(page)
            live = {"site.sha256": b"same", "123/index.html": page}

            def read(path, limit):
                if path not in live:
                    raise FileNotFoundError(path)
                return live[path]

            self.assertFalse(matches(root, read))
            for value in (b"<html>old</html>", b"corrupt", b""):
                live["123/"] = value
                self.assertFalse(matches(root, read))
            live["123/"] = page
            self.assertTrue(matches(root, read))
