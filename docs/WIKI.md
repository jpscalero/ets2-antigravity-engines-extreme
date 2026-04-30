# 📘 Antigravity Engines - Technical Wiki

Welcome to the official technical documentation for the Antigravity Extreme Engines suite.

## 🔬 Physics & Torque Curves
One of the main challenges of high-horsepower mods in ETS2 is the "launch jump" or "infinite spinning" caused by the Prism3D engine's physics when encountering massive torque at low RPMs.

### Stability Protocol
Our engines use a specialized `torque_curve` that dampens power at the lowest RPMs:
- **300-440 RPM**: 0% to 20% power. This allows for a smooth startup.
- **1000-1500 RPM**: 100% power (Peak Torque).
- **2100+ RPM**: Gradual falloff to 80% to maintain engine longevity and prevent over-revving.

### Torque Calculation
We use a standardized ratio of **4.8 Nm per HP**. 
*Example: 30,000 HP = 144,000 Nm.*

## 🚛 Truck Compatibility
The mod is designed to be plug-and-play for all native SCS trucks. Each truck has its own internal folder within `def/vehicle/truck/` to ensure no internal conflicts.

### List of Supported Trucks:
- DAF (2021, XD, XF, Euro 6)
- Iveco (Hi-Way, Stralis, S-Way)
- MAN (TGX, TGX 2020, Euro 6)
- Mercedes-Benz (Actros, New Actros)
- Renault (Magnum, Premium, T)
- Scania (R, Streamline, R 2016, S 2016)
- Volvo (FH16, FH16 2012)

## 🛠 Automation Scripts
We provide two powerful scripts in the `/scripts` directory:

1. **`generator.py`**: Rebuilds all 12,000+ `.sii` files (599 engines x 21+ trucks) in seconds.
2. **`packer.py`**: Automatically compresses the `mod_files` into a game-ready `.scs` archive.

---
*For further support, please open an issue in the main repository.*
