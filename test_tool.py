import unittest
from tool import run


class Tests(unittest.TestCase):
    def test_example(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        import json
        with TemporaryDirectory() as folder:
            self.assertEqual(run(folder), "[]")
            for filename in ("a.wav", "b.wav"):
                (Path(folder) / filename).write_bytes(b"sample")
            self.assertEqual(json.loads(run(folder))[1]["duplicate_of"], "a.wav")

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run(*['missing-folder'])
