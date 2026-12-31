"""Proves the fixed pack only lost chest files. Usage: python3 tests/compare_with_official.py fixed.zip"""
import io
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import fix_chests  # noqa: E402


def read_entries(pack: bytes) -> dict[str, bytes]:
    with zipfile.ZipFile(io.BytesIO(pack)) as archive:
        return {entry.filename: archive.read(entry) for entry in archive.infolist() if not entry.is_dir()}


def main() -> int:
    official = read_entries(
        fix_chests.download_pack(fix_chests.fetch_url, fix_chests.PACK_URL, fix_chests.PACK_SHA512)
    )
    fixed = read_entries(Path(sys.argv[1]).read_bytes())
    removed = sorted(official.keys() - fixed.keys())
    altered = [name for name in fixed if fixed[name] != official.get(name)]
    print("Removed:", *removed, sep="\n  ")
    print(f"{len(removed)} removed, {len(altered)} added or altered, {len(fixed) - len(altered)} identical to the official pack")
    return int(bool(altered) or not all(fix_chests.is_chest_file(name) for name in removed))


if __name__ == "__main__":
    sys.exit(main())
