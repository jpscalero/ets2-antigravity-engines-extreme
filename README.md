# 🚀 Power Extreme Engines System v1.1

![Banner](banner.png)

**🇬🇧 English** · [🇪🇸 Español](README.es.md)

[![Release](https://img.shields.io/github/v/release/jpscalero/power-extreme-engines?sort=semver)](https://github.com/jpscalero/power-extreme-engines/releases)
[![CI](https://github.com/jpscalero/power-extreme-engines/actions/workflows/ci.yml/badge.svg)](https://github.com/jpscalero/power-extreme-engines/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![Wiki](https://img.shields.io/badge/docs-GitHub%20Wiki-blue.svg)](https://github.com/jpscalero/power-extreme-engines/wiki)

High-performance engine suite for **Euro Truck Simulator 2** and **American Truck Simulator** (v1.58+). It adds 599 engines per truck, from 100 HP to 30,000 HP in 50 HP steps.

The same repository includes the companion mod **Power Extreme Money x44.8**, which multiplies all job income by 44.8 in both games.

---

## 📦 Packages

| Game | Package | Trucks | Engines | Install folder |
| --- | --- | ---: | ---: | --- |
| Euro Truck Simulator 2 | `Power_Extreme_Engines_ETS2_v1.1.scs` | 26 | 15,574 | `Documents/Euro Truck Simulator 2/mod` |
| American Truck Simulator | `Power_Extreme_Engines_ATS_v1.1.scs` | 19 | 11,381 + 177 stock | `Documents/American Truck Simulator/mod` |

Download the packages from the [latest release](https://github.com/jpscalero/power-extreme-engines/releases) or build them with the scripts.

### 💰 Money x44.8 companion mod

| Game | Package | Effect | Install folder |
| --- | --- | --- | --- |
| Euro Truck Simulator 2 | `Power_Extreme_Money_x44.8_ETS2_v1.1.scs` | Job income x44.8 | `Documents/Euro Truck Simulator 2/mod` |
| American Truck Simulator | `Power_Extreme_Money_x44.8_ATS_v1.1.scs` | Job income x44.8 | `Documents/American Truck Simulator/mod` |

It multiplies by 44.8 the fixed revenue and all income coefficients for Freight Market, Cargo Market, Quick Jobs and hired drivers. Expenses, fines, XP and starting money stay unchanged. Details: [docs/MONEY.md](docs/MONEY.md) · [docs/MONEY.es.md](docs/MONEY.es.md).

---

## ✨ Features

- **Massive catalog:** 599 engines (100 HP to 30,000 HP, step 50 HP) for every supported truck.
- **All engines from level 1:** every MegaPower engine uses `unlock: 0`. The ATS package also overrides the 177 stock truck engines with `unlock: 0`, so the full engine list is available from level 1.
- **Stable torque curve:** custom `torque_curve` that limits power at very low RPM to reduce launch jumps and wheel spin.
- **Correct internal names:** every engine accessory uses the real internal truck name (`eng_<hp>.<truck>.engine`).
- **Original sounds:** every engine includes the truck's own `sound.sui`.
- **Two games, two packages:** ETS2 and ATS use separate source folders and `.scs` files.
- **Money x44.8 companion mod:** multiplies all job income by 44.8 with the native economy file and only five changed values.
- **Automated quality checks:** shared spec, generator, packer, validator, 27 unit tests and GitHub Actions CI.

### Technical summary

| Parameter | Value |
| --- | --- |
| Power range | 100 HP – 30,000 HP |
| Power step | 50 HP |
| Torque | 4.8 Nm per HP (30,000 HP = 144,000 Nm) |
| Idle / limit RPM | 650 / 2500 RPM |
| Price | 2 |
| Icon | `engine_01` |
| Engine template | `scripts/mod_spec.py` |

---

## 🚛 Supported trucks

### Euro Truck Simulator 2 (26)

| Brand | Truck | Internal folder |
| --- | --- | --- |
| DAF | DAF 2021 | `daf.2021` |
| DAF | DAF XD | `daf.xd` |
| DAF | DAF XF 105 | `daf.xf` |
| DAF | DAF XF Electric | `daf.xf_electric` |
| DAF | DAF XF Euro 6 | `daf.xf_euro6` |
| Iveco | Stralis Hi-Way | `iveco.hiway` |
| Iveco | Stralis | `iveco.stralis` |
| Iveco | S-Way | `iveco.sway` |
| MAN | TGX | `man.tgx` |
| MAN | TGX 2020 | `man.tgx_2020` |
| MAN | TGX Euro 6 | `man.tgx_euro6` |
| Mercedes-Benz | Actros | `mercedes.actros` |
| Mercedes-Benz | New Actros | `mercedes.actros2014` |
| Renault | E-Tech T | `renault.etech_t` |
| Renault | Magnum | `renault.magnum` |
| Renault | Premium | `renault.premium` |
| Renault | T | `renault.t` |
| Scania | R | `scania.r` |
| Scania | R 2016 | `scania.r_2016` |
| Scania | S 2016 | `scania.s_2016` |
| Scania | S 2024e | `scania.s_2024e` |
| Scania | Streamline | `scania.streamline` |
| Volvo | FH16 (2009) | `volvo.fh16` |
| Volvo | FH16 2012 | `volvo.fh16_2012` |
| Volvo | FH 2021 | `volvo.fh_2021` |
| Volvo | FH 2024 | `volvo.fh_2024` |

### American Truck Simulator (19)

| Brand | Truck | Internal folder |
| --- | --- | --- |
| Freightliner | Cascadia 2019 | `freightliner.cascadia2019` |
| Freightliner | Cascadia 2024 | `freightliner.cascadia2024` |
| International | 9900i | `intnational.9900i` |
| International | LoneStar | `intnational.lonestar` |
| International | LT | `intnational.lt` |
| Kenworth | T680 | `kenworth.t680` |
| Kenworth | T680 2022 | `kenworth.t680_2022` |
| Kenworth | W900 | `kenworth.w900` |
| Mack | Anthem | `mack.anthem` |
| Mack | Pinnacle | `mack.pinnacle` |
| Peterbilt | 389 | `peterbilt.389` |
| Peterbilt | 579 | `peterbilt.579` |
| Volvo | VNL | `volvo.vnl` |
| Volvo | VNL 2018 | `volvo.vnl2018` |
| Volvo | VNL 2025 | `volvo.vnl2025` |
| Volvo | VNR Electric | `volvo.vnr_e` |
| Western Star | 49X | `westernstar.49x` |
| Western Star | 5700XE | `westernstar.5700xe` |
| Western Star | 57X | `westernstar.57x` |

See [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md) for the full table with engine folders and notes.

---

## 📥 Installation

1. Download the `.scs` file for your game from the [Releases](https://github.com/jpscalero/power-extreme-engines/releases) page.
2. Copy it to the `mod` folder of your game:
   - **ETS2:** `Documents/Euro Truck Simulator 2/mod`
   - **ATS:** `Documents/American Truck Simulator/mod`
3. Start the game and open **Mod Manager**.
4. Activate the mod and confirm the changes.
5. Buy or upgrade a truck and select any engine in the list (MegaPower or stock). All are available from level 1.

More details and troubleshooting: [docs/INSTALL.md](docs/INSTALL.md).

---

## 🛠 Build, test and validate

No external Python packages are needed. Python 3.9 or newer is enough.

```bash
# 1. Rebuild all engine .sii files and both Money x44.8 economy files
python scripts/generator.py
python scripts/money_generator.py

# 2. Run the unit tests
python -m unittest discover -s tests -v

# 3. Validate sources (manifest, trucks, 26,955 engine files, Money x44.8)
python scripts/validate.py

# 4. Build all four .scs packages (engines + Money x44.8)
python scripts/packer.py

# 5. Validate the built packages
python scripts/validate.py --packages
```

Useful options:

| Command | Purpose |
| --- | --- |
| `python scripts/generator.py --game ets2` | Rebuild only ETS2 files |
| `python scripts/generator.py --game ats` | Rebuild only ATS files |
| `python scripts/packer.py --output-dir dist` | Write the `.scs` files into `dist/` |
| `python scripts/packer.py --mod money` | Build only the two Money x44.8 packages |
| `python scripts/validate.py --game ats --packages` | Validate only ATS sources and package |

More details: [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md).

---

## 📂 Repository structure

```text
.
├── .github/
│   ├── ISSUE_TEMPLATE/          # Bug report and feature request forms
│   ├── workflows/ci.yml         # Tests, generator check and validation
│   ├── workflows/release.yml    # Builds and publishes both .scs on tags
│   ├── dependabot.yml           # Weekly GitHub Actions updates
│   └── pull_request_template.md
├── docs/
│   ├── COMPATIBILITY.md         # Supported trucks per game (EN)
│   ├── COMPATIBILITY.es.md      # Supported trucks per game (ES)
│   ├── DEVELOPMENT.md           # Build, test and release workflow (EN)
│   ├── DEVELOPMENT.es.md        # Build, test and release workflow (ES)
│   ├── INSTALL.md               # Installation guide and troubleshooting (EN)
│   ├── INSTALL.es.md            # Installation guide and troubleshooting (ES)
│   ├── MONEY.md                 # Power Extreme Money x44.8 guide (EN)
│   ├── MONEY.es.md              # Guía de Power Extreme Money x44.8 (ES)
│   ├── WIKI.md                  # Technical notes (EN)
│   └── WIKI.es.md               # Technical notes (ES)
├── mod_files/                   # ETS2 engine source: def/vehicle/truck/<truck>/engine/*.sii
├── mod_files_ats/               # ATS engine source: def/vehicle/truck/<truck>/engine/*.sii
├── money_files/                 # ETS2 Money x44.8 source: def/economy_data.sii
├── money_files_ats/             # ATS Money x44.8 source: def/economy_data.sii
├── money_mod/                   # Money x44.8 manifest, description and icon
├── money_templates/             # Stock economy_data.sii templates (ETS2 + ATS)
├── scripts/
│   ├── mod_spec.py              # Single source of truth: trucks, range, templates, Money x44.8 values
│   ├── generator.py             # Writes the engine files
│   ├── money_generator.py       # Writes the Money x44.8 economy files
│   ├── packer.py                # Builds the four .scs packages
│   └── validate.py              # Checks manifests, sources and packages
├── tests/
│   └── test_mod.py              # Unit tests (standard library unittest)
├── CHANGELOG.md / CHANGELOG.es.md
├── CODE_OF_CONDUCT.md / CODE_OF_CONDUCT.es.md
├── CONTRIBUTING.md / CONTRIBUTING.es.md
├── LICENSE
├── README.md / README.es.md
├── SECURITY.md / SECURITY.es.md
├── manifest.sii                 # Package version and metadata
├── description.txt              # In-game description (EN/ES)
└── mod_icon.jpg
```

---

## 🇪🇸 Español

Toda la documentación está también en español. Empieza por [README.es.md](README.es.md) y [docs/INSTALL.es.md](docs/INSTALL.es.md).

---

## 📚 Documentation / Documentación

- [GitHub Wiki](https://github.com/jpscalero/power-extreme-engines/wiki) (English + Español)
- [Installation guide](docs/INSTALL.md) · [Guía de instalación](docs/INSTALL.es.md)
- [Money x44.8 guide](docs/MONEY.md) · [Guía Money x44.8](docs/MONEY.es.md)
- [Compatibility list](docs/COMPATIBILITY.md) · [Lista de compatibilidad](docs/COMPATIBILITY.es.md)
- [Development and release workflow](docs/DEVELOPMENT.md) · [Desarrollo y publicación](docs/DEVELOPMENT.es.md)
- [Technical wiki](docs/WIKI.md) · [Wiki técnica](docs/WIKI.es.md)
- [Changelog](CHANGELOG.md) · [Cambios](CHANGELOG.es.md)
- [Contributing](CONTRIBUTING.md) · [Contribuir](CONTRIBUTING.es.md)
- [Security policy](SECURITY.md) · [Seguridad](SECURITY.es.md)
- [Code of Conduct](CODE_OF_CONDUCT.md) · [Código de conducta](CODE_OF_CONDUCT.es.md)
- [README en español](README.es.md)

## ⚖ License

This project is licensed under the **MIT License**. See [LICENSE](LICENSE).

Developed by [jpscalero](https://github.com/jpscalero).
