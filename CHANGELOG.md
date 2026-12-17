# Changelog

**🇬🇧 English** · [🇪🇸 Español](CHANGELOG.es.md)

All notable changes to this project will be documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project uses [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- ATS stock engines unlocked: all 177 stock engine files of the 19 ATS trucks are included with `unlock: 0` (extracted from ATS 1.62.2.2), so every engine in the ATS truck configurator is available from level 1. ETS2 stock engines are unchanged.
- Power Extreme Money x44.8 companion mod for ETS2 and ATS: multiplies job income by 44.8 with the native economy file and only five changed values.
- Damage disabled: truck, trailer and cargo no longer take damage (zero damage coefficients in `def/damage_data.sii`) in both the engines and Money x44.8 packages.
- Money x44.8 tooling: `scripts/money_generator.py`, stock templates in `money_templates/`, metadata in `money_mod/`, packer and validator support, package files `Power_Extreme_Money_x44.8_ETS2_v1.1.scs` and `Power_Extreme_Money_x44.8_ATS_v1.1.scs`.
- Documentation for the Money x44.8 mod: `docs/MONEY.md` and `docs/MONEY.es.md`.
- Shared specification module (`scripts/mod_spec.py`) as the single source of truth for trucks, power range and the engine template.
- Validator (`scripts/validate.py`) for manifest, source trees and built `.scs` packages.
- Unit test suite (`tests/test_mod.py`) using the standard library `unittest`.
- CI workflow (`ci.yml`) that runs tests, checks generated files and validates sources and packages.
- Community files: issue forms, pull request template, Dependabot configuration and `.editorconfig`.
- Documentation: installation guide, compatibility tables, development and release guide.

### Changed
- Money mod multiplier raised by 40% from x20 to x28 and then by 60% to x44.8: same five income values, with x44.8 as the new default.
- Packer reads the package version from `manifest.sii` and accepts `--output-dir`.
- Release workflow now runs tests and validation before publishing and uses a package wildcard.
- Contributing and security policies updated for ETS2 + ATS.

### Fixed
- Packages now include ZIP directory entries, so the game lists the new MegaPower engines in the truck configurator.
- `@include "sound.sui"` now starts at column 0 in every engine file, as the SII parser requires.
- Mod manifest category changed from the invalid `engine` value to `tuning_parts`.
- Mod icon replaced with a JPG of 276x162 px (`mod_icon.jpg`), the format required by the Mod Manager.
- Validator now checks manifest categories, icon format and dimensions, and the `@include` column position.

## [1.1.0] - 2026-12-16
### Added
- American Truck Simulator support: 599 engines for each of the 19 native ATS trucks (`mod_files_ats`).
- Separate ETS2 and ATS `.scs` packages.
- Original truck engine sounds (`@include "sound.sui"`).
- Missing ETS2 trucks: Renault T, Scania (R, Streamline, R 2016, S 2016, S 2024e) and Volvo (FH16, FH16 2012, FH 2021, FH 2024).

### Fixed
- Mercedes-Benz New Actros folder and accessory names: `mercedes.actros_2014` -> `mercedes.actros2014`.
- `generator.py` now matches the shipped engine files and uses correct truck folder names.
- `packer.py` now builds both packages from absolute paths.
- Release workflow now uses `actions/setup-python`.

## [1.0.0] - 2026-04-30
### Added
- Initial release of Power Extreme Engines.
- 599 custom engines for all native trucks.
- HP range: 100 HP to 30,000 HP.
- Custom torque curves for physics stability.
- Automation scripts for generation and packing.
- Professional bilingual documentation (EN/ES).
- GitHub Actions CI/CD workflow.
