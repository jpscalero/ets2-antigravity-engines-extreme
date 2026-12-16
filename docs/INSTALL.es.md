# Guía de instalación

[🇬🇧 English](INSTALL.md) · **🇪🇸 Español**

## Requisitos

- Euro Truck Simulator 2 **o** American Truck Simulator, versión 1.58 o superior.
- El paquete correcto para tu juego:
  - Motores ETS2: `Power_Extreme_Engines_ETS2_v1.1.scs`
  - Motores ATS: `Power_Extreme_Engines_ATS_v1.1.scs`
  - Money x44.8 ETS2: `Power_Extreme_Money_x44.8_ETS2_v1.1.scs`
  - Money x44.8 ATS: `Power_Extreme_Money_x44.8_ATS_v1.1.scs`

## Pasos

1. Cierra el juego.
2. Abre la carpeta `mod` de tu juego en Documentos:
   - ETS2: `Documentos\Euro Truck Simulator 2\mod`
   - ATS: `Documentos\American Truck Simulator\mod`
   Si la carpeta no existe, créala.
3. Copia el archivo `.scs` en la carpeta `mod`. No lo descomprimas.
4. Inicia el juego y abre el **Gestor de Mods**.
5. Busca **Power Extreme Engines**, selecciónalo y pásalo a la lista de mods activos de la derecha.
6. Confirma los cambios. El juego recargará el perfil.
7. Ve a un concesionario o garaje y abre la lista de motores de un camión compatible. Elige cualquier motor **MegaPower** (de 100 HP a 30.000 HP).
8. El mismo mod incluye los nombres de motor para todos los camiones compatibles, así que un solo archivo sirve para todos.

### No uses los dos paquetes en el mismo juego

Cada juego necesita solo su archivo `.scs`. No mezcles las carpetas de origen de ETS2 y ATS al crear el mod.

### Mod Money x44.8

**Power Extreme Money x44.8** es un mod complementario independiente. Se instala igual:

1. Copia `Power_Extreme_Money_x44.8_ETS2_v1.1.scs` (ETS2) o `Power_Extreme_Money_x44.8_ATS_v1.1.scs` (ATS) en la carpeta `mod`.
2. Abre el **Gestor de Mods** y activa **Power Extreme Money x44.8**.
3. Confirma y carga el perfil. Los pagos del Mercado de fletes, Mercado de carga, Trabajos rápidos y conductores contratados se multiplican por 44.8.
4. Usa solo un mod de economía a la vez. Si otro mod cambia `def/economy_data.sii`, deja este mod por encima o desactiva el otro.
5. El mod Money no entra en conflicto con Power Extreme Engines. Puedes activar los dos.

Detalles completos: [MONEY.es.md](MONEY.es.md).

### Solución de problemas

| Problema | Qué revisar |
| --- | --- |
| El mod no aparece en el Gestor de Mods | El archivo debe estar en la carpeta `mod` del juego correcto y terminar en `.scs`. No lo renombres a `.zip`. |
| El mod está activo pero no hay motores | Comprueba que el camión está en [COMPATIBILITY.es.md](COMPATIBILITY.es.md). El nombre interno debe coincidir con la versión actual del juego. |
| Un camión no tiene motores MegaPower | Su nombre interno puede haber cambiado o es un camión moddeado. Abre un issue con el camión y tu `game.log.txt`. |
| Conflictos con otros mods | Coloca este mod por encima de los mods que cambian los motores del mismo camión. |
| Errores del juego | Abre `Documentos\<juego>\game.log.txt` y busca `Power Extreme` o `engine`. |
| Los precios de Money x44.8 se ven normales | Comprueba que **Power Extreme Money x44.8** está activo, por encima de otros mods de economía, y recarga el perfil. Ver [MONEY.es.md](MONEY.es.md). |

### Desinstalar

Desactiva el mod en el **Gestor de Mods**, confirma, cierra el juego y borra el archivo `.scs` de la carpeta `mod`. Antes de hacerlo, cambia los camiones que usen un motor MegaPower a un motor original para evitar un accesorio inexistente.

---

Ver también: [Compatibilidad](COMPATIBILITY.es.md) · [Money x44.8](MONEY.es.md) · [Desarrollo](DEVELOPMENT.es.md) · [Wiki técnica](WIKI.es.md) · [Preguntas frecuentes en la wiki](https://github.com/jpscalero/power-extreme-engines/wiki/Preguntas-Frecuentes-ES)
