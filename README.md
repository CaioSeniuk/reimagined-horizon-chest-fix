# reimagined-horizon-chest-fix

**English** | [Português (Brasil)](README.pt-BR.md)

> [!IMPORTANT]
> **FOR HORIZON ONLY.** This resource pack fix is made for [Horizon](https://playhorizon.dev), the Rust reimplementation of Minecraft: Java
> Edition. It is **not** meant for the original Minecraft, Fabric, Forge, NeoForge or Bedrock, and was not tested there.
>
> **Game version:** Minecraft **26.4.1**, on Horizon `nightly-2026-12-30-66610a2`.

Fixes the broken chests of the [Reimagined](https://modrinth.com/resourcepack/reimagined) resource pack
in [Horizon](https://playhorizon.dev), a Rust reimplementation of Minecraft: Java Edition.

![Chest with a floating lid and an invisible body](docs/broken-chest.jpg)

## The problem

With Reimagined enabled in Horizon, the chest lid floats and the body disappears. The defect is only visual.

Reimagined replaces the chest model with one in the OptiFine format (`.jem`), whose parts show or hide
as the lid opens. Horizon does not seem to build that model correctly.
Disabling Reimagined makes the defect go away.

## The fix

The script makes a copy of the pack without the chest models and textures, so the game uses its default chests again.
Both have to go together, because the textures were drawn for those models.

**This repository does not contain Reimagined.** The pack is all rights reserved, so the script downloads
the official file from its author's Modrinth page, checks its SHA-512 and changes it on your computer.
Do not redistribute the generated file.

## Is it safe?

[![Verify](https://github.com/CaioSeniuk/reimagined-horizon-chest-fix/actions/workflows/verify.yml/badge.svg)](https://github.com/CaioSeniuk/reimagined-horizon-chest-fix/actions/workflows/verify.yml)

Do not take our word for it. [SECURITY.md](SECURITY.md) shows how to read the script before running it and how to prove that
the new pack only lost chest files.

## How to use it

Requirement: Python 3.10 or newer.

1. Create the fixed pack in the current folder:

   ```bash
   curl -fsSL https://raw.githubusercontent.com/CaioSeniuk/reimagined-horizon-chest-fix/v1.0.0/fix_chests.py | python3 -
   ```

2. Add it to Horizon:

   ```bash
   horizon-launcher packs add Reimagined_v1.63.7-horizon-no-chests.zip
   ```

3. In the game, open **Options → Resource Packs**, disable the original Reimagined and enable the one with
   `no-chests` in its name. Both show the same description, so check the file name.

To use a file you already have, including another version or one converted by Horizon Translator:

```bash
python3 fix_chests.py my-reimagined.zip -o fixed.zip
```

The script never changes the original file or overwrites an existing one.

## What changes

| Item | Result |
|---|---|
| Regular, double, trapped, copper and ender chests | Back to the default look, or to that of another enabled pack |
| Chest icon in the inventory | Still Reimagined's |
| Boats and minecarts with chests | Unchanged |
| Chest sounds | Unchanged |
| Rest of the pack | Identical to the original |

In version 1.63.7, 91 files are removed:

- `optifine/cem/`: `chest`, `trapped_chest` and `ender_chest`, with their `_left`, `_right` and `_large` variants,
  including the folders for each game version
- `assets/minecraft/textures/entity/chest/`: the whole folder

## Compatibility

| | Version |
|---|---|
| Reimagined | 1.63.7 |
| Horizon | `nightly-2026-12-30-66610a2` |
| Minecraft | 26.4.1 |

## If chests still look broken

- Check that the original Reimagined is disabled.
- Another pack may have chest models in the same format. **Fresh Animations: Extensions** does.
  Disable it to test.

## Tests

```bash
python3 -m unittest
```

## Credits

Reimagined is made by **Reijvi**. Download, rate and support the pack on its
[official page](https://modrinth.com/resourcepack/reimagined). This project is not affiliated with its author
or with Horizon.

## License

Code in this repository is under the [MIT license](LICENSE). It does not cover the game, mods, packs or shaders, which
belong to their authors.
