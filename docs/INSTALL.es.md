# Guía de instalación

[🇬🇧 English](INSTALL.md) · **🇪🇸 Español**

## Requisitos

- Euro Truck Simulator 2 **o** American Truck Simulator, versión 1.58 o superior.
- El paquete correcto para tu juego:
  - ETS2: `Antigravity_Extreme_Engines_ETS2_v1.1.scs`
  - ATS: `Antigravity_Extreme_Engines_ATS_v1.1.scs`

## Pasos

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
8. El mismo mod incluye los nombres de motor para todos los camiones compatibles, así que un solo archivo sirve para todos.

### No uses los dos paquetes en el mismo juego

Cada juego necesita solo su archivo `.scs`. No mezcles las carpetas de origen de ETS2 y ATS al crear el mod.

### Solución de problemas

| Problema | Qué revisar |
| --- | --- |
| El mod no aparece en el Gestor de Mods | El archivo debe estar en la carpeta `mod` del juego correcto y terminar en `.scs`. No lo renombres a `.zip`. |
| El mod está activo pero no hay motores | Comprueba que el camión está en [COMPATIBILITY.es.md](COMPATIBILITY.es.md). El nombre interno debe coincidir con la versión actual del juego. |
| Un camión no tiene motores MegaPower | Su nombre interno puede haber cambiado o es un camión moddeado. Abre un issue con el camión y tu `game.log.txt`. |
| Conflictos con otros mods | Coloca este mod por encima de los mods que cambian los motores del mismo camión. |
| Errores del juego | Abre `Documentos\<juego>\game.log.txt` y busca `Antigravity` o `engine`. |

### Desinstalar

Desactiva el mod en el **Gestor de Mods**, confirma, cierra el juego y borra el archivo `.scs` de la carpeta `mod`. Antes de hacerlo, cambia los camiones que usen un motor MegaPower a un motor original para evitar un accesorio inexistente.

---

Ver también: [Compatibilidad](COMPATIBILITY.es.md) · [Desarrollo](DEVELOPMENT.es.md) · [Wiki técnica](WIKI.es.md) · [Preguntas frecuentes en la wiki](https://github.com/jpscalero/ets2-antigravity-engines-extreme/wiki/Preguntas-Frecuentes-ES)
