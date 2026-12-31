#!/usr/bin/env python3
"""Builds a copy of the Reimagined resource pack without its chests, which Horizon draws broken.

Example: python3 fix_chests.py
         python3 fix_chests.py my-reimagined.zip -o fixed.zip
"""
import argparse
import copy
import hashlib
import io
import re
import sys
import urllib.request
import zipfile
from collections.abc import Callable
from pathlib import Path

# Reimagined is all rights reserved, so this project ships no pack files: the official one is
# downloaded from its author's Modrinth page and changed only on the player's computer.
PACK_URL = (
    "https://cdn.modrinth.com/data/ta5dy0aA/versions/3tFrhmJ5/"
    "%C2%A7aReimagined%C2%A70_%C2%A78%5Bv1.63.7%5D%C2%A70.zip"
)
PACK_SHA512 = (
    "2bd746f3c2f6c2f804ba69d5238e0effee1425b1d03b90631b2c8cda19a5f470"
    "cea9161f228b084b2368e147a4618f8b6e4cec56c5971590e727828958e42f8b"
)
DEFAULT_OUTPUT = Path("Reimagined_v1.63.7-horizon-no-chests.zip")

# Models and textures go together: the textures are laid out for these models, not for vanilla's.
# Chest boats and minecarts use other files and stay.
CHEST_FILE = re.compile(
    r"optifine/cem/(trapped_|ender_)?chest(_left|_right|_large)?\.jem$"
    r"|assets/minecraft/textures/entity/chest/."
)


class ChestFixError(Exception):
    """A problem the player can act on. Example: raise ChestFixError("pack.zip not found")"""


def is_chest_file(name: str) -> bool:
    """Tells whether a pack file belongs to a chest block.

    Example: is_chest_file("assets/minecraft/optifine/cem/chest.jem")  # True
    """
    return CHEST_FILE.search(name) is not None


def fetch_url(url: str) -> bytes:
    """Downloads a file. Example: fetch_url(PACK_URL)"""
    request = urllib.request.Request(url, headers={"User-Agent": "reimagined-horizon-chest-fix"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def download_pack(fetch: Callable[[str], bytes], url: str, sha512: str) -> bytes:
    """Downloads the pack and checks it. Example: download_pack(fetch_url, PACK_URL, PACK_SHA512)"""
    try:
        pack = fetch(url)
    except OSError as error:
        raise ChestFixError(f"could not download {url}: {error}") from error
    found = hashlib.sha512(pack).hexdigest()
    if found != sha512:
        raise ChestFixError(f"unexpected downloaded file: SHA-512 {found}, expected {sha512}")
    return pack


def remove_chests(pack: bytes) -> tuple[bytes, int]:
    """Returns the pack without chest files, and how many were removed.

    Example: fixed, removed = remove_chests(Path("pack.zip").read_bytes())
    """
    output = io.BytesIO()
    removed = 0
    with zipfile.ZipFile(io.BytesIO(pack)) as source, zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as fixed:
        for entry in source.infolist():
            if is_chest_file(entry.filename):
                # The official zip also lists its folders; those are dropped but are not files.
                removed += not entry.is_dir()
                continue
            # writestr changes the entry it receives, which would corrupt later reads of the source.
            fixed.writestr(copy.copy(entry), source.read(entry))
    return output.getvalue(), removed


def read_pack(path: Path | None) -> bytes:
    """Reads the given pack, or downloads the official one. Example: read_pack(Path("pack.zip"))"""
    if path is None:
        print("Downloading Reimagined v1.63.7 from Modrinth (about 36 MB)...")
        return download_pack(fetch_url, PACK_URL, PACK_SHA512)
    try:
        return path.read_bytes()
    except OSError as error:
        raise ChestFixError(f"could not read {path}: {error}") from error


def write_fixed_pack(source: Path | None, output: Path) -> int:
    """Writes the fixed pack and returns how many files were removed.

    Example: write_fixed_pack(None, Path("fixed.zip"))
    """
    if output.exists():
        raise ChestFixError(f"{output} already exists; delete it or choose another name with -o")
    try:
        fixed, removed = remove_chests(read_pack(source))
    except zipfile.BadZipFile as error:
        raise ChestFixError(f"{source} is not a valid .zip: {error}") from error
    if removed == 0:
        raise ChestFixError(f"{source} has no custom chests; expected a Reimagined .zip")
    output.write_bytes(fixed)
    return removed


def main() -> int:
    """Runs the command line. Example: sys.exit(main())"""
    parser = argparse.ArgumentParser(description="Makes a copy of Reimagined without its chests, for Horizon.")
    parser.add_argument("pack", nargs="?", type=Path, help="your Reimagined .zip (default: download the official one)")
    parser.add_argument("-o", "--output", type=Path, default=DEFAULT_OUTPUT, help="file to create (default: %(default)s)")
    options = parser.parse_args()
    try:
        removed = write_fixed_pack(options.pack, options.output)
    except ChestFixError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    print(f"Done: {options.output.resolve()} ({removed} chest files removed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
