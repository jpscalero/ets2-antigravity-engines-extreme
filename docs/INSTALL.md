# Installation guide

**🇬🇧 English** · [🇪🇸 Español](INSTALL.es.md)

## Requirements

- Euro Truck Simulator 2 **or** American Truck Simulator, version 1.58 or newer.
- The correct package for your game:
  - ETS2 engines: `Power_Extreme_Engines_ETS2_v1.1.scs`
  - ATS engines: `Power_Extreme_Engines_ATS_v1.1.scs`
  - ETS2 Money x44.8: `Power_Extreme_Money_x44.8_ETS2_v1.1.scs`
  - ATS Money x44.8: `Power_Extreme_Money_x44.8_ATS_v1.1.scs`

## Steps

1. Close the game.
2. Open the `mod` folder of your game in Documents:
   - ETS2: `Documents\Euro Truck Simulator 2\mod`
   - ATS: `Documents\American Truck Simulator\mod`
   If the folder does not exist, create it.
3. Copy the `.scs` file into the `mod` folder. Do not unpack it.
4. Start the game and open **Mod Manager**.
5. Find **Power Extreme Engines**, select it and move it to the active list on the right.
6. Confirm the changes. The game will reload the profile.
7. Go to a truck dealer or garage and open the engine list of a supported truck. Select any **MegaPower** engine (100 HP to 30,000 HP).
8. The same mod includes the engine names for every supported truck, so one file works for all of them.

### Do not use both packages in the same game

Each game only needs its own `.scs` file. Do not mix ETS2 and ATS source folders when you build the mod.

### Money x44.8 mod

**Power Extreme Money x44.8** is a separate companion mod. It is installed in the same way:

1. Copy `Power_Extreme_Money_x44.8_ETS2_v1.1.scs` (ETS2) or `Power_Extreme_Money_x44.8_ATS_v1.1.scs` (ATS) into the `mod` folder.
2. Open **Mod Manager** and activate **Power Extreme Money x44.8**.
3. Confirm and load the profile. Job payments in Freight Market, Cargo Market, Quick Jobs and hired drivers are multiplied by 44.8.
4. Use only one economy mod at a time. If another mod changes `def/economy_data.sii`, keep this mod above it or deactivate the other one.
5. The Money mod does not conflict with Power Extreme Engines. You can activate both.

Full details: [MONEY.md](MONEY.md).

### Troubleshooting

| Problem | Check |
| --- | --- |
| The mod does not appear in Mod Manager | The file must be in the `mod` folder of the correct game and must end in `.scs`. Do not rename it to `.zip`. |
| The mod is active but has no engines | Check that the truck is in [COMPATIBILITY.md](COMPATIBILITY.md). The internal name must match the current game version. |
| A truck has no MegaPower engines | Its internal name may have changed or it may be a modded truck. Open an issue with the truck name and your `game.log.txt`. |
| Other mods conflict | Put this mod above mods that change the same truck engine files. |
| Game errors | Open `Documents\<game>\game.log.txt` and search for `Power Extreme` or `engine`. |
| Money x44.8 prices look normal | Check that **Power Extreme Money x44.8** is active, above other economy mods, and reload the profile. See [MONEY.md](MONEY.md). |

### Uninstall

Open **Mod Manager**, deactivate the mod, confirm, close the game and delete the `.scs` file from the `mod` folder. Trucks that use a MegaPower engine must be changed back to a stock engine first, or the game will report a missing accessory.

---

See also: [Compatibility](COMPATIBILITY.md) · [Money x44.8](MONEY.md) · [Development](DEVELOPMENT.md) · [Technical wiki](WIKI.md) · [FAQ on the wiki](https://github.com/jpscalero/power-extreme-engines/wiki/FAQ)
