# Historial de cambios

[🇬🇧 English](CHANGELOG.md) · **🇪🇸 Español**

Todos los cambios importantes de este proyecto se documentan en este archivo.

El formato sigue [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) y el proyecto usa [Versionado Semántico](https://semver.org/lang/es/).

## [Unreleased]

### Añadido
- Motores de serie de ATS desbloqueados: los 177 archivos de motor de serie de los 19 camiones de ATS se incluyen con `unlock: 0` (extraídos de ATS 1.62.2.2), así que todos los motores del configurador de ATS están disponibles desde el nivel 1. Los motores de serie de ETS2 no cambian.
- Mod complementario Power Extreme Money x44.8 para ETS2 y ATS: multiplica por 44.8 las ganancias de los trabajos con el archivo de economía nativo y solo cinco valores cambiados.
- Daño desactivado: el camión, el remolque y la carga ya no reciben daño (coeficientes de daño a cero en `def/damage_data.sii`) en los paquetes de motores y de Money x44.8.
- Herramientas de Money x44.8: `scripts/money_generator.py`, plantillas originales en `money_templates/`, metadatos en `money_mod/`, soporte en empaquetador y validador, y paquetes `Power_Extreme_Money_x44.8_ETS2_v1.1.scs` y `Power_Extreme_Money_x44.8_ATS_v1.1.scs`.
- Documentación del mod Money x44.8: `docs/MONEY.es.md` y `docs/MONEY.md`.
- Módulo de especificación compartida (`scripts/mod_spec.py`) como fuente única para camiones, rango de potencia y plantilla del motor.
- Validador (`scripts/validate.py`) para el manifiesto, las fuentes y los paquetes `.scs`.
- Suite de pruebas unitarias (`tests/test_mod.py`) con `unittest` de la librería estándar.
- Workflow de CI (`ci.yml`) que ejecuta pruebas, comprueba los archivos generados y valida fuentes y paquetes.
- Archivos de comunidad: formularios de issues (inglés y español), plantilla de pull request, configuración de Dependabot y `.editorconfig`.
- Documentación bilingüe (inglés y español): README, guía de instalación, tablas de compatibilidad, guía de desarrollo y wiki técnica.
- Versiones en español de todas las guías y políticas: `README.es.md`, `docs/*.es.md`, `CONTRIBUTING.es.md`, `SECURITY.es.md`, `CODE_OF_CONDUCT.es.md` y `CHANGELOG.es.md`.

### Cambiado
- Multiplicador del mod de dinero subido un 40 % de x20 a x28 y después un 60 % a x44.8: mismos cinco valores de ingreso, con x44.8 como nuevo valor por defecto.
- El empaquetador lee la versión del paquete desde `manifest.sii` y acepta `--output-dir`.
- El workflow de release ejecuta pruebas y validaciones antes de publicar y usa un comodín para los paquetes.
- Políticas de contribución y seguridad actualizadas para ETS2 + ATS.
- Los archivos de motor usan LF en Git mediante `.gitattributes` para dar el mismo resultado en Windows y Linux.

### Corregido
- Los paquetes incluyen ahora entradas de directorio ZIP, para que el juego muestre los nuevos motores MegaPower en el configurador del camión.
- `@include "sound.sui"` ahora empieza en la columna 0 en todos los archivos de motor, como exige el analizador SII.
- Categoría del manifiesto cambiada del valor inválido `engine` a `tuning_parts`.
- Icono del mod sustituido por un JPG de 276x162 px (`mod_icon.jpg`), el formato que exige el Gestor de Mods.
- El validador comprueba ahora las categorías del manifiesto, el formato y tamaño del icono y la posición de columna de `@include`.

## [1.1.0] - 2026-12-16
### Añadido
- Soporte de American Truck Simulator: 599 motores para cada uno de los 19 camiones nativos de ATS (`mod_files_ats`).
- Paquetes `.scs` separados para ETS2 y ATS.
- Sonidos originales del camión (`@include "sound.sui"`).
- Camiones de ETS2 que faltaban: Renault T, Scania (R, Streamline, R 2016, S 2016, S 2024e) y Volvo (FH16, FH16 2012, FH 2021, FH 2024).

### Corregido
- Carpeta y nombres de accesorio del Mercedes-Benz New Actros: `mercedes.actros_2014` -> `mercedes.actros2014`.
- `generator.py` ahora coincide con los archivos de motor publicados y usa los nombres de carpeta correctos.
- `packer.py` crea los dos paquetes usando rutas absolutas.
- El workflow de release usa `actions/setup-python`.

## [1.0.0] - 2026-04-30
### Añadido
- Primera versión de Power Extreme Engines.
- 599 motores personalizados para todos los camiones nativos.
- Rango: de 100 HP a 30.000 HP.
- Curvas de par personalizadas para estabilidad física.
- Scripts de generación y empaquetado.
- Documentación bilingüe (EN/ES).
- Primer workflow de GitHub Actions.
