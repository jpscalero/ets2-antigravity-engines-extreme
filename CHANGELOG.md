# Changelog

All notable changes to this project will be documented in this file.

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
- Initial release of Antigravity Extreme Engines.
- 599 custom engines for all native trucks.
- HP range: 100 HP to 30,000 HP.
- Custom torque curves for physics stability.
- Automation scripts for generation and packing.
- Professional bilingual documentation (EN/ES).
- GitHub Actions CI/CD workflow.
