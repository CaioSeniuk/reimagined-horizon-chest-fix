"""Run with: python3 -m unittest"""
import hashlib
import io
import tempfile
import unittest
import zipfile
from pathlib import Path

import fix_chests

CEM = "assets/minecraft/optifine/cem/"
KEPT = {
    "pack.mcmeta": b"{}",
    CEM + "chest_boat.jem": b"boat",
    CEM + "chest_minecart2.jem": b"minecart",
    CEM + "cow.jem": b"cow",
    "assets/minecraft/textures/entity/chest_boat/oak.png": b"oak",
    "assets/minecraft/models/item/chest.json": b"icon",
    "assets/minecraft/sounds/block/chest/open.ogg": b"sound",
}
CHESTS = {
    CEM + "chest.jem": b"1",
    CEM + "ender_chest.jem": b"2",
    CEM + "trapped_chest_large.jem": b"3",
    "26.3/" + CEM + "chest_left.jem": b"4",
    "assets/minecraft/textures/entity/chest/normal.png": b"5",
}


def build_pack(files: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as pack:
        for name, content in files.items():
            pack.writestr(name, content)
    return buffer.getvalue()


class FakePackServer:
    """Stands in for Modrinth."""

    def __init__(self, content: bytes, error: OSError | None = None) -> None:
        self.content = content
        self.error = error

    def fetch(self, url: str) -> bytes:
        if self.error:
            raise self.error
        return self.content


class RemoveChestsTest(unittest.TestCase):
    def test_removes_only_chest_blocks(self) -> None:
        fixed, removed = fix_chests.remove_chests(build_pack(KEPT | CHESTS))
        with zipfile.ZipFile(io.BytesIO(fixed)) as pack:
            self.assertEqual({name: pack.read(name) for name in pack.namelist()}, KEPT)
        self.assertEqual(removed, len(CHESTS))

    def test_drops_chest_folders_without_counting_them(self) -> None:
        folder = "assets/minecraft/textures/entity/chest/copperstuffs/"
        fixed, removed = fix_chests.remove_chests(build_pack(KEPT | CHESTS | {folder: b""}))
        with zipfile.ZipFile(io.BytesIO(fixed)) as pack:
            self.assertNotIn(folder, pack.namelist())
        self.assertEqual(removed, len(CHESTS))


class DownloadPackTest(unittest.TestCase):
    def test_returns_verified_pack(self) -> None:
        sha512 = hashlib.sha512(b"pack").hexdigest()
        self.assertEqual(fix_chests.download_pack(FakePackServer(b"pack").fetch, "url", sha512), b"pack")

    def test_rejects_unexpected_content(self) -> None:
        with self.assertRaisesRegex(fix_chests.ChestFixError, "expected abc"):
            fix_chests.download_pack(FakePackServer(b"other").fetch, "url", "abc")

    def test_reports_network_failure(self) -> None:
        server = FakePackServer(b"", OSError("offline"))
        with self.assertRaisesRegex(fix_chests.ChestFixError, "offline"):
            fix_chests.download_pack(server.fetch, "url", "abc")


class WriteFixedPackTest(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.source = Path(folder.name, "pack.zip")
        self.output = Path(folder.name, "fixed.zip")

    def assert_rejected(self, message: str) -> None:
        with self.assertRaisesRegex(fix_chests.ChestFixError, message):
            fix_chests.write_fixed_pack(self.source, self.output)

    def test_writes_new_file_and_keeps_source(self) -> None:
        original = build_pack(KEPT | CHESTS)
        self.source.write_bytes(original)
        self.assertEqual(fix_chests.write_fixed_pack(self.source, self.output), len(CHESTS))
        self.assertTrue(zipfile.is_zipfile(self.output))
        self.assertEqual(self.source.read_bytes(), original)

    def test_never_overwrites(self) -> None:
        self.source.write_bytes(build_pack(CHESTS))
        self.output.write_bytes(b"mine")
        self.assert_rejected("already exists")
        self.assertEqual(self.output.read_bytes(), b"mine")

    def test_rejects_pack_without_chests(self) -> None:
        self.source.write_bytes(build_pack(KEPT))
        self.assert_rejected("no custom chests")
        self.assertFalse(self.output.exists())

    def test_rejects_file_that_is_not_a_zip(self) -> None:
        self.source.write_bytes(b"text")
        self.assert_rejected("not a valid .zip")

    def test_reports_missing_file(self) -> None:
        self.assert_rejected("could not read")


if __name__ == "__main__":
    unittest.main()
