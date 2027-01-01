# Tripo CLI

Tripo CLI **0.11.6** is an optional addition to the [Windows toolkit](../../docs/SETUP.md). The [installer](../../scripts/install_windows.py) uses the bundled Node.js and runs `npm ci --ignore-scripts` against the [lockfile](package-lock.json). Existing global Node.js and Tripo installations stay in place.

## Install and check the local copy

For a new installation, run the first command below from the repository root. For an existing FMHY installation, use the [update command with `--tripo`](../../docs/SETUP.md#update-an-existing-fmhy-launcher) instead and set `CREATOR_TOOLKIT_ROOT` to that installation. Then run the version and help commands.

```powershell
python scripts/install_windows.py --tripo
python scripts/toolkit_runtime.py tripo --version
python scripts/toolkit_runtime.py tripo --help
```

The version should match [package.json](package.json). If you see `Unknown tool tripo`, run `python scripts/toolkit_runtime.py list` and check which installation is active. The [launcher](../../scripts/toolkit_runtime.py) uses the mapped Node.js executable to open the installed CLI.

These checks run locally. Generation requires a [Tripo account](https://studio.tripo3d.ai/cli) and may use credits. Keep credentials out of this repository.
