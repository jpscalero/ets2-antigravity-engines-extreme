# 📘 Power Extreme Engines - Technical Wiki

**🇬🇧 English** · [🇪🇸 Español](WIKI.es.md)

Welcome to the official technical documentation for the Power Extreme Engines suite.

Related docs: [Installation](INSTALL.md) · [Compatibility](COMPATIBILITY.md) · [Development](DEVELOPMENT.md).

## 🔬 Physics & Torque Curves
One of the main challenges of high-horsepower mods in ETS2/ATS is the "launch jump" or "infinite spinning" caused by the Prism3D engine's physics when encountering massive torque at low RPMs.

### Stability Protocol
Our engines use a specialized `torque_curve` that dampens power at the lowest RPMs:

| RPM | Torque factor | Purpose |
| ---: | ---: | --- |
| 300 | 0.0 | Smooth start |
| 440 | 0.1 | Low-RPM damping |
| 1000 | 1.0 | Peak torque starts |
| 1500 | 1.0 | Peak torque ends |
| 2100 | 0.7 | High-RPM falloff |
| 2500 | 0.0 | Rev limit |

Other engine values:

| Attribute | Value |
| --- | --- |
| `torque` | `int(hp * 4.8)` |
| `volume` | `16.0` |
| `rpm_idle` | `650` |
| `rpm_limit` / `rpm_limit_neutral` | `2500` |
| `rpm_range_power` | `(1000, 1500)` |
| `rpm_range_engine_brake` | `(1500, 2500)` |
| `engine_brake` | `2.0` |
| `resistance_torque` | `250` |
| `price` | `2` |
| `unlock` | `0` (available from level 1) |
| `icon` | `engine_01` |
| Sound | `@include "sound.sui"` (the truck's own sound set) |

### Torque Calculation
We use a standardized ratio of **4.8 Nm per HP**.
*Example: 30,000 HP = 144,000 Nm.*

## 🔧 SII file format

Each engine file lives at `def/vehicle/truck/<truck>/engine/eng_<hp>.sii` and looks like this:

```text
SiiNunit
{
accessory_engine_data : eng_30000.kenworth.w900.engine
{
	name: "MegaPower 30000 HP"
	price: 2
	unlock: 0
	info[]: "30000 @@hp@@ (144000 @@nm@@)"
	icon: "engine_01"

	torque: 144000
	volume: 16.0
	...
@include "sound.sui"
}
}
```

Rules enforced by `scripts/validate.py`:

- The folder must be the real internal truck name.
- The unit name must be `eng_<hp>.<truck>.engine`.
- `torque` must equal `int(hp * 4.8)`.
- `unlock` must be `0` so every engine is available from level 1.
- `@include "sound.sui"` must be present at column 0 (no tab or spaces before `@include`).
- Braces must be balanced and the file must match the generator template.

### Stock engine overrides (ATS)
The ATS source tree also includes the 177 stock engine files of the 19 ATS trucks. They come from ATS 1.62.2.2 and only change `unlock` to `0`; names, prices, torque, sounds and curves stay the same. The validator checks that each stock override has `unlock: 0` in the source tree and in the package. ETS2 stock engine files are not changed.

## 🚛 Truck Compatibility
Each engine file goes into the truck's own `def/vehicle/truck/<truck>/engine/` folder and uses the truck's original `sound.sui`.

### ETS2 Trucks (26):
- DAF: `daf.2021`, `daf.xd`, `daf.xf`, `daf.xf_electric`, `daf.xf_euro6`
- Iveco: `iveco.hiway`, `iveco.stralis`, `iveco.sway`
- MAN: `man.tgx`, `man.tgx_2020`, `man.tgx_euro6`
- Mercedes-Benz: `mercedes.actros`, `mercedes.actros2014`
- Renault: `renault.etech_t`, `renault.magnum`, `renault.premium`, `renault.t`
- Scania: `scania.r`, `scania.r_2016`, `scania.s_2016`, `scania.s_2024e`, `scania.streamline`
- Volvo: `volvo.fh16`, `volvo.fh16_2012`, `volvo.fh_2021`, `volvo.fh_2024`

### ATS Trucks (19):
- Freightliner: `freightliner.cascadia2019`, `freightliner.cascadia2024`
- International: `intnational.9900i`, `intnational.lonestar`, `intnational.lt`
- Kenworth: `kenworth.t680`, `kenworth.t680_2022`, `kenworth.w900`
- Mack: `mack.anthem`, `mack.pinnacle`
- Peterbilt: `peterbilt.389`, `peterbilt.579`
- Volvo: `volvo.vnl`, `volvo.vnl2018`, `volvo.vnl2025`, `volvo.vnr_e`
- Western Star: `westernstar.49x`, `westernstar.5700xe`, `westernstar.57x`

See [COMPATIBILITY.md](COMPATIBILITY.md) for the full tables with engine folders.

## 🛠 Automation Scripts
We provide three scripts in the `/scripts` directory:

1. **`generator.py`**: Rebuilds all engine `.sii` files for ETS2 (`mod_files`) and ATS (`mod_files_ats`) from `mod_spec.py`.
2. **`packer.py`**: Compresses the source folders into game-ready `.scs` archives for both games. The version comes from `manifest.sii`.
3. **`validate.py`**: Checks the manifest, source trees and, with `--packages`, the built `.scs` files.

---
*For further support, please open an issue in the main repository.*
