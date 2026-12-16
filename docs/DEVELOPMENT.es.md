# Guía de desarrollo

[🇬🇧 English](DEVELOPMENT.md) · **🇪🇸 Español**

## Requisitos

- Python 3.9 o superior. No hace falta instalar librerías externas.
- Git.

## Estructura del proyecto

| Ruta | Función |
| --- | --- |
| `scripts/mod_spec.py` | Fuente única: camiones, rango de potencia, relación de par, plantilla y nombres de paquete. |
| `scripts/generator.py` | Escribe todos los `.sii` de motor para ETS2 (`mod_files/`) y ATS (`mod_files_ats/`). |
| `scripts/money_generator.py` | Escribe los archivos `def/economy_data.sii` de Money x44.8 para ETS2 (`money_files/`) y ATS (`money_files_ats/`). |
| `scripts/packer.py` | Crea los cuatro paquetes `.scs` (motores + Money x44.8) con las carpetas de origen y los metadatos. |
| `scripts/validate.py` | Comprueba los dos manifiestos, las carpetas de camiones, cada motor, los dos archivos de Money x44.8 y, con `--packages`, todos los `.scs`. |
| `tests/test_mod.py` | Pruebas unitarias con `unittest` de la librería estándar. |
| `mod_files/` | Código fuente de motores de ETS2 (`def/vehicle/truck/<truck>/engine/*.sii`). |
| `mod_files_ats/` | Código fuente de motores de ATS (`def/vehicle/truck/<truck>/engine/*.sii`). |
| `money_files/`, `money_files_ats/` | Código fuente de Money x44.8 (`def/economy_data.sii`). |
| `money_templates/` | Plantillas originales de economía que usa `money_generator.py`. |
| `money_mod/` | Manifiesto, descripción e icono de Money x44.8. |
| `manifest.sii` | Metadatos del mod de motores. `package_version` controla los nombres de todos los `.scs`. |

## Comandos diarios

```bash
# Regenerar todo
python scripts/generator.py
python scripts/money_generator.py

# Ejecutar las pruebas
python -m unittest discover -s tests -v

# Validar el código fuente
python scripts/validate.py

# Crear los paquetes en la raíz del repositorio
python scripts/packer.py

# Validar también los paquetes creados
python scripts/validate.py --packages
```

El validador devuelve código de salida `0` solo cuando pasan todas las comprobaciones. GitHub Actions ejecuta los mismos comandos en `.github/workflows/ci.yml`.

## Cambiar la plantilla de motor

1. Edita `ENGINE_TEMPLATE` o las constantes de `scripts/mod_spec.py`.
2. Ejecuta `python scripts/generator.py`.
3. Revisa un ejemplo del diff, por ejemplo `git diff mod_files_ats/def/vehicle/truck/kenworth.w900/engine/eng_30000.sii`.
4. Ejecuta las pruebas y el validador.
5. Haz commit del cambio del script junto con los archivos regenerados.

No edites los `.sii` generados a mano. El validador compara cada archivo con la plantilla y avisará de cualquier diferencia.

## Actualizar el mod Money x44.8

Los cinco valores multiplicados están en `MONEY_STOCK` dentro de `scripts/mod_spec.py`. Los archivos originales completos de economía están en `money_templates/`.

1. Extrae `def/economy_data.sii` del nuevo `def.scs` de cada juego.
2. Sustituye `money_templates/economy_data_ets2.sii` o `money_templates/economy_data_ats.sii` por el archivo original limpio.
3. Actualiza `MONEY_STOCK` si SCS cambió algún valor original.
4. Ejecuta `python scripts/money_generator.py`.
5. Ejecuta las pruebas y el validador. Haz commit de plantillas, scripts y archivos regenerados juntos.

No edites los archivos de `money_files*/` a mano. El validador los compara con la salida del generador.

## Añadir o quitar un camión compatible

1. Añade o quita el nombre interno y el nombre visible en `ETS2_TRUCKS` o `ATS_TRUCKS` dentro de `scripts/mod_spec.py`.
   - El nombre interno es el nombre de la carpeta dentro de `def/vehicle/truck/` en los archivos del juego.
   - El nombre del accesorio debe ser `eng_<hp>.<truck>.engine`.
2. Ejecuta `python scripts/generator.py`.
3. Borra las carpetas antiguas de camiones eliminados en `mod_files*/def/vehicle/truck/` (el validador las marca como inesperadas).
4. Actualiza `README.md`, `README.es.md`, `docs/COMPATIBILITY.md`, `docs/COMPATIBILITY.es.md` y las páginas de la wiki. La prueba `test_docs_list_all_trucks` comprueba que cada camión aparece en esas listas.
5. Ejecuta las pruebas y el validador.

## Publicar una versión nueva

1. Cambia `package_version` en `manifest.sii` (y los nombres de paquete en `README.md`, `README.es.md`, `docs/INSTALL.md`, `docs/INSTALL.es.md`, `docs/COMPATIBILITY.md`, `docs/COMPATIBILITY.es.md` si aparecen).
2. Pasa las entradas de `Unreleased` de `CHANGELOG.md` y `CHANGELOG.es.md` a la nueva versión con su fecha.
3. Ejecuta las pruebas, el validador y el empaquetador en local.
4. Haz commit y push a `master`.
5. Crea y sube un tag anotado, por ejemplo:

   ```bash
   git tag -a v1.2 -m "Power Extreme Engines v1.2"
   git push origin v1.2
   ```

6. El workflow `Pack and Release Mod` ejecuta pruebas, valida fuentes y paquetes, crea los cuatro `.scs` y publica una release de GitHub. El workflow busca `Power_Extreme_*.scs`, así que no hace falta tocarlo para nuevas versiones.

## Integración continua

| Workflow | Disparador | Qué hace |
| --- | --- | --- |
| `CI` | Push a `master` y pull requests | Ejecuta pruebas, comprueba que los archivos generados coinciden con la plantilla (`git diff --exit-code`), valida el código fuente, crea y valida los paquetes. |
| `Pack and Release Mod` | Push de un tag `v*` | Ejecuta pruebas, valida, crea los dos paquetes, los valida y publica la release de GitHub. |
