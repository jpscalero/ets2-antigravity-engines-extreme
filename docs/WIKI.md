# 📘 Antigravity Engines - Technical Wiki

Welcome to the official technical documentation for the Antigravity Extreme Engines suite.

## 🔬 Physics & Torque Curves
One of the main challenges of high-horsepower mods in ETS2/ATS is the "launch jump" or "infinite spinning" caused by the Prism3D engine's physics when encountering massive torque at low RPMs.

### Stability Protocol
Our engines use a specialized `torque_curve` that dampens power at the lowest RPMs:
- **300-440 RPM**: 0% to 10% power. This allows for a smooth startup.
- **1000-1500 RPM**: 100% power (Peak Torque).
- **2100+ RPM**: Falloff to 70% to maintain engine longevity and prevent over-revving.

### Torque Calculation
We use a standardized ratio of **4.8 Nm per HP**.
*Example: 30,000 HP = 144,000 Nm.*

## 🚛 Truck Compatibility
Each engine file is placed in the truck's own `def/vehicle/truck/<truck>/engine/` folder and includes the truck's original `sound.sui`.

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

## 🛠 Automation Scripts
We provide two powerful scripts in the `/scripts` directory:

1. **`generator.py`**: Rebuilds all engine `.sii` files for ETS2 (`mod_files`) and ATS (`mod_files_ats`).
2. **`packer.py`**: Compresses the source folders into game-ready `.scs` archives for both games.

---
*For further support, please open an issue in the main repository.*
