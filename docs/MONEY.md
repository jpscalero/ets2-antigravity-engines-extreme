# 💰 Power Extreme Money x44.8

**🇬🇧 English** · [🇪🇸 Español](MONEY.es.md)

Power Extreme Money x44.8 is a companion mod for **Euro Truck Simulator 2** and **American Truck Simulator** (v1.58+). It multiplies all job income by **44.8** while keeping the rest of the economy unchanged. The x44.8 multiplier is 60% more than the previous x28 version.

---

## 📦 Packages

| Game | Package | Install folder |
| --- | --- | --- |
| Euro Truck Simulator 2 | `Power_Extreme_Money_x44.8_ETS2_v1.1.scs` | `Documents/Euro Truck Simulator 2/mod` |
| American Truck Simulator | `Power_Extreme_Money_x44.8_ATS_v1.1.scs` | `Documents/American Truck Simulator/mod` |

Download them from the [latest release](https://github.com/jpscalero/power-extreme-engines/releases) or build them with the scripts.

---

## ✨ What the mod changes

The mod replaces `def/economy_data.sii` with the game's own native economy file. Only these five income values are multiplied by 44.8:

| Field | What it pays | ETS2 stock | ETS2 x44.8 | ATS stock | ATS x44.8 |
| --- | --- | ---: | ---: | ---: | ---: |
| `fixed_revenue` | Fixed part of every job payment | 600 | 26,880 | 600 | 26,880 |
| `revenue_coef_per_km` | Freight Market and online/external jobs | 0.9 | 40.32 | 0.9 | 40.32 |
| `cargo_market_revenue_coef_per_km` | Cargo Market (own trailer) | 1.0 | 44.8 | 1.0 | 44.8 |
| `driver_revenue_coef_per_km` | Quick Jobs and hired drivers (freight/quick jobs) | 0.67 | 30.016 | 0.67 | 30.016 |
| `driver_cargo_market_revenue_coef_per_km` | Hired drivers (Cargo Market) | 0.70 | 31.36 | 0.77 | 34.496 |

Every other line of the economy file is identical to the stock game file for that game (currency, time zone, fuel costs, fines, experience, delivery windows, garage prices, loan data, etc.).

### Jobs covered

- **Freight Market:** x44.8 payment per km and x44.8 fixed revenue.
- **Cargo Market (own trailer):** x44.8 payment per km and x44.8 fixed revenue.
- **Quick Jobs:** x44.8 payment per km and x44.8 fixed revenue.
- **Hired drivers:** x44.8 income coefficient for both freight-style and Cargo Market jobs.

### What the mod does NOT change

- Fuel price, fuel consumption, fuel notes or AdBlue consumption.
- Fines, tolls, ferry/train prices, cargo damage penalties or abandoned job fine.
- Truck, trailer, garage or upgrade prices; loans and bank interest.
- XP gain, skill bonuses, level reward bonus or parking bonuses.
- Starting money, map, cargo definitions, trucks, trailers or companies.
- Expenses are not multiplied. Only income is multiplied by 44.8.

This keeps the multiplier exact: a job that pays X without the mod pays 44.8 × X with the mod.

---

## 📥 Installation

1. Close the game.
2. Copy the package for your game into its `mod` folder:
   - ETS2: `Documents\Euro Truck Simulator 2\mod`
   - ATS: `Documents\American Truck Simulator\mod`
3. Start the game and open **Mod Manager**.
4. Find **Power Extreme Money x44.8** and move it to the active list on the right.
5. Confirm the changes and load your profile.
6. Open the job market or Freight Market. Job prices now show the x44.8 value.

### Important notes

- **Use only one economy mod at a time.** ETS2 and ATS load only one `def/economy_data.sii` file. If another economy mod is active, put **Power Extreme Money x44.8** above it. Do not combine two multipliers.
- **No DLC required.** The mod only uses base-game economy data.
- **Safe for existing profiles.** It does not edit save games or profile files.
- Job offers already on the market refresh their price when the mod is loaded.
- The mod is independent from **Power Extreme Engines**. You can use one mod or both at the same time.

---

## 🧪 Compatibility

- Euro Truck Simulator 2 v1.58+.
- American Truck Simulator v1.58+.
- Each package contains only its game's files. Do not use the ETS2 package in ATS or the reverse.
- After a major game update, SCS Software can add or change fields in `def/economy_data.sii`. The validator and generator help update the mod from a new game file (see below).

---

## 🛠 Build, test and validate

```bash
# Rebuild both economy_data.sii files from the stock templates
python scripts/money_generator.py

# Run all unit tests
python -m unittest discover -s tests -v

# Validate sources (engines + Money x44.8)
python scripts/validate.py

# Build all four .scs packages (engines + Money x44.8)
python scripts/packer.py

# Build only the two Money x44.8 packages
python scripts/packer.py --mod money

# Validate the built packages
python scripts/validate.py --packages
```

Updating after a game patch:

1. Extract `def/economy_data.sii` from the new `def.scs` of each game.
2. Replace `money_templates/economy_data_ats.sii` (ATS) or `money_templates/economy_data_ets2.sii` (ETS2) with the clean stock file.
3. Update the stock values in `MONEY_STOCK` inside `scripts/mod_spec.py` if SCS changed them.
4. Run `python scripts/money_generator.py`, the tests and the validator.

---

## 📂 Files

| Path | Purpose |
| --- | --- |
| `money_templates/economy_data_ets2.sii` | Stock ETS2 economy template |
| `money_templates/economy_data_ats.sii` | Stock ATS economy template (extracted from ATS 1.58 `def.scs`) |
| `money_files/def/economy_data.sii` | Generated ETS2 mod file (x44.8) |
| `money_files_ats/def/economy_data.sii` | Generated ATS mod file (x44.8) |
| `money_mod/manifest.sii` | Mod metadata (`category[]: "other"`, version 1.1) |
| `money_mod/description.txt` | In-game description (EN/ES) |
| `money_mod/mod_icon.jpg` | Mod icon (276x162 JPEG) |
| `scripts/money_generator.py` | Applies the x44.8 multiplier to the stock templates |

---

## 🔧 Troubleshooting

| Problem | Check |
| --- | --- |
| Mod does not appear in Mod Manager | The file must be in the correct `mod` folder and end in `.scs`. Do not rename it to `.zip`. |
| Job prices look normal | Make sure the mod is active, above other economy mods, and reload the profile. |
| Game shows an economy mod conflict | Deactivate other mods that replace `def/economy_data.sii`. Only one can work. |
| Game errors | Open `Documents\<game>\game.log.txt` and search for `economy_data` or `Power Extreme Money`. |

---

## 🗑 Uninstall

Open **Mod Manager**, deactivate the mod, confirm, close the game and delete the `.scs` file from the `mod` folder. Prices return to the stock game values.
