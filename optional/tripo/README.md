# Tripo CLI

Use `python scripts/install_windows.py --tripo` from the repository root, or add `--tripo` to the [FMHY update command](../../docs/SETUP.md). This installs Tripo CLI 0.11.6 in the release directory using the bundled Node.js, npm’s lockfile and `--ignore-scripts`. Existing global Node.js and Tripo installations stay in place.

```powershell
python scripts/toolkit_runtime.py tripo --version
python scripts/toolkit_runtime.py tripo --help
```

Setup checks the version locally. Generation requires a [Tripo account](https://studio.tripo3d.ai/cli) and may use credits. Keep credentials out of this repository.
