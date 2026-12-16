# Development guide

**🇬🇧 English** · [🇪🇸 Español](DEVELOPMENT.es.md)

## Requirements

- Python 3.9 or newer. No third-party packages are required.
- Git.

## Project layout

| Path | Purpose |
| --- | --- |
| `scripts/mod_spec.py` | Single source of truth: truck lists, power range, torque ratio, template, package names. |
| `scripts/generator.py` | Writes all engine `.sii` files for ETS2 (`mod_files/`) and ATS (`mod_files_ats/`). |
| `scripts/packer.py` | Builds both `.scs` packages from the source folders and the root metadata files. |
| `scripts/validate.py` | Checks the manifest, the truck folders, every engine file and, with `--packages`, the `.scs` archives. |
| `tests/test_mod.py` | Unit tests using the standard library `unittest`. |
| `mod_files/` | ETS2 source tree (`def/vehicle/truck/<truck>/engine/*.sii`). |
| `mod_files_ats/` | ATS source tree (`def/vehicle/truck/<truck>/engine/*.sii`). |
| `manifest.sii` | Mod metadata. `package_version` controls the `.scs` file names. |

## Daily commands

```bash
# Rebuild everything
python scripts/generator.py

# Run tests
python -m unittest discover -s tests -v

# Validate sources
python scripts/validate.py

# Build packages into the repository root
python scripts/packer.py

# Validate the built packages too
python scripts/validate.py --packages
```

The validator returns exit code `0` only when every check passes. GitHub Actions runs the same commands in `.github/workflows/ci.yml`.

## Changing the engine template

1. Edit `ENGINE_TEMPLATE` or the constants in `scripts/mod_spec.py`.
2. Run `python scripts/generator.py`.
3. Review a sample diff, for example `git diff mod_files_ats/def/vehicle/truck/kenworth.w900/engine/eng_30000.sii`.
4. Run the tests and the validator.
5. Commit the script change together with the regenerated files.

Do not edit the generated `.sii` files by hand. The validator compares every file with the template and will report a mismatch.

## Adding or removing a supported truck

1. Add or remove the internal folder name and display name in `ETS2_TRUCKS` or `ATS_TRUCKS` in `scripts/mod_spec.py`.
   - The internal name is the folder name under `def/vehicle/truck/` in the game archives.
   - The accessory name must be `eng_<hp>.<truck>.engine`.
2. Run `python scripts/generator.py`.
3. Remove stale folders of deleted trucks from `mod_files*/def/vehicle/truck/` (the validator reports them as unexpected).
4. Update `README.md` and `docs/COMPATIBILITY.md`. The unit test `test_docs_list_all_trucks` checks that every truck appears in both files.
5. Run the tests and the validator.

## Releasing a new version

1. Update `package_version` in `manifest.sii` (and `README.md`, `docs/INSTALL.md`, `docs/COMPATIBILITY.md` if the package name appears there).
2. Move the `Unreleased` entries in `CHANGELOG.md` to the new version and date.
3. Run the tests, the validator and the packer locally.
4. Commit the changes and push them to `master`.
5. Create and push an annotated tag, for example:

   ```bash
   git tag -a v1.2 -m "Antigravity Extreme Engines v1.2"
   git push origin v1.2
   ```

6. The `Pack and Release Mod` workflow runs the tests, validates sources and packages, builds the two `.scs` files and publishes a GitHub release with them. The workflow matches `Antigravity_Extreme_Engines_*.scs`, so new versions do not need workflow edits.

## Continuous integration

| Workflow | Trigger | What it does |
| --- | --- | --- |
| `CI` | Push to `master` and pull requests | Runs tests, checks that generated files match the template (`git diff --exit-code`), validates sources, builds and validates packages. |
| `Pack and Release Mod` | Tag push `v*` | Runs tests, validates, builds both packages, validates them and publishes the GitHub release. |
