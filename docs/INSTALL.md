# Installation guide

**🇬🇧 English** · [🇪🇸 Español](INSTALL.es.md)

## Requirements

- Euro Truck Simulator 2 **or** American Truck Simulator, version 1.58 or newer.
- The correct package for your game:
  - ETS2: `Antigravity_Extreme_Engines_ETS2_v1.1.scs`
  - ATS: `Antigravity_Extreme_Engines_ATS_v1.1.scs`

## Steps

1. Close the game.
2. Open the `mod` folder of your game in Documents:
   - ETS2: `Documents\Euro Truck Simulator 2\mod`
   - ATS: `Documents\American Truck Simulator\mod`
   If the folder does not exist, create it.
3. Copy the `.scs` file into the `mod` folder. Do not unpack it.
4. Start the game and open **Mod Manager**.
5. Find **Antigravity Extreme Engines**, select it and move it to the active list on the right.
6. Confirm the changes. The game will reload the profile.
7. Go to a truck dealer or garage and open the engine list of a supported truck. Select any **MegaPower** engine (100 HP to 30,000 HP).
8. The same mod includes the engine names for every supported truck, so one file works for all of them.

### Do not use both packages in the same game

Each game only needs its own `.scs` file. Do not mix ETS2 and ATS source folders when you build the mod.

### Troubleshooting

| Problem | Check |
| --- | --- |
| The mod does not appear in Mod Manager | The file must be in the `mod` folder of the correct game and must end in `.scs`. Do not rename it to `.zip`. |
| The mod is active but has no engines | Check that the truck is in [COMPATIBILITY.md](COMPATIBILITY.md). The internal name must match the current game version. |
| A truck has no MegaPower engines | Its internal name may have changed or it may be a modded truck. Open an issue with the truck name and your `game.log.txt`. |
| Other mods conflict | Put this mod above mods that change the same truck engine files. |
| Game errors | Open `Documents\<game>\game.log.txt` and search for `Antigravity` or `engine`. |

### Uninstall

Open **Mod Manager**, deactivate the mod, confirm, close the game and delete the `.scs` file from the `mod` folder. Trucks that use a MegaPower engine must be changed back to a stock engine first, or the game will report a missing accessory.

---

See also: [Compatibility](COMPATIBILITY.md) · [Development](DEVELOPMENT.md) · [Technical wiki](WIKI.md) · [FAQ on the wiki](https://github.com/jpscalero/ets2-antigravity-engines-extreme/wiki/FAQ)
