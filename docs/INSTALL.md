# Installation guide / Guía de instalación

## English

### Requirements

- Euro Truck Simulator 2 **or** American Truck Simulator, version 1.58 or newer.
- The correct package for your game:
  - ETS2: `Antigravity_Extreme_Engines_ETS2_v1.1.scs`
  - ATS: `Antigravity_Extreme_Engines_ATS_v1.1.scs`

### Steps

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

## Español

### Requisitos

- Euro Truck Simulator 2 **o** American Truck Simulator, versión 1.58 o superior.
- El paquete correcto para tu juego:
  - ETS2: `Antigravity_Extreme_Engines_ETS2_v1.1.scs`
  - ATS: `Antigravity_Extreme_Engines_ATS_v1.1.scs`

### Pasos

1. Cierra el juego.
2. Abre la carpeta `mod` de tu juego en Documentos:
   - ETS2: `Documentos\Euro Truck Simulator 2\mod`
   - ATS: `Documentos\American Truck Simulator\mod`
   Si la carpeta no existe, créala.
3. Copia el archivo `.scs` en la carpeta `mod`. No lo descomprimas.
4. Inicia el juego y abre el **Gestor de Mods**.
5. Busca **Antigravity Extreme Engines**, selecciónalo y pásalo a la lista de mods activos de la derecha.
6. Confirma los cambios. El juego recargará el perfil.
7. Ve a un concesionario o garaje y abre la lista de motores de un camión compatible. Elige cualquier motor **MegaPower** (de 100 HP a 30.000 HP).

### Si algo no funciona

| Problema | Qué revisar |
| --- | --- |
| El mod no aparece en el Gestor de Mods | El archivo debe estar en la carpeta `mod` del juego correcto y terminar en `.scs`. No lo renombres a `.zip`. |
| El mod está activo pero no hay motores | Comprueba que el camión está en [COMPATIBILITY.md](COMPATIBILITY.md). El nombre interno debe coincidir con la versión actual del juego. |
| Un camión no tiene motores MegaPower | Su nombre interno puede haber cambiado o es un camión moddeado. Abre un issue con el camión y tu `game.log.txt`. |
| Conflictos con otros mods | Coloca este mod por encima de los mods que cambian los motores del mismo camión. |
| Errores del juego | Abre `Documentos\<juego>\game.log.txt` y busca `Antigravity` o `engine`. |

### Desinstalar

Desactiva el mod en el **Gestor de Mods**, confirma, cierra el juego y borra el archivo `.scs` de la carpeta `mod`. Antes de hacerlo, cambia los camiones que usen un motor MegaPower a un motor original para evitar un accesorio inexistente.
