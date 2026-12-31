# Security

[Português](SECURITY.pt-BR.md)

You should not have to trust us. Check the script before running it:

1. **Download, read, then run**, instead of piping it straight into Python:

   ```bash
   curl -fsSLO https://raw.githubusercontent.com/CaioSeniuk/reimagined-horizon-chest-fix/v1.0.0/fix_chests.py
   less fix_chests.py
   python3 fix_chests.py
   ```

2. **Compare the result with the official pack.** From a clone, this lists every difference and fails if anything other
   than chest files changed:

   ```bash
   python3 fix_chests.py -o fixed.zip
   python3 tests/compare_with_official.py fixed.zip
   ```

3. **Look at the public checks.** [GitHub Actions](https://github.com/CaioSeniuk/reimagined-horizon-chest-fix/actions/workflows/verify.yml)
   runs the tests and this comparison on GitHub's machines on every change and every week. The logs are public.

## What the script does

- Downloads Reimagined from its author's page on Modrinth and stops if its SHA-512 is not the expected one
- Writes one new `.zip`, and never overwrites a file

It uses only Python's standard library. It does not use `sudo`, run other programs, read other files, send data anywhere
or start with the system.

## What this does not prove

No automatic check can prove that software is free of malicious code. The comparison shows that the pack only lost
chest files; it does not review the original Reimagined.

## Report a problem

[Open an issue](https://github.com/CaioSeniuk/reimagined-horizon-chest-fix/issues).
