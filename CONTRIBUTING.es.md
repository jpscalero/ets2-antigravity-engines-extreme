# Contribuir a Antigravity Engines

[🇬🇧 English](CONTRIBUTING.md) · **🇪🇸 Español**

Gracias por querer contribuir. Esta guía explica cómo informar de problemas y cómo preparar un cambio.

## Informar de errores

- Abre un issue con el formulario **Reporte de error**.
- Incluye el juego (ETS2 o ATS), versión del juego, versión del mod, camión y HP del motor.
- Adjunta las líneas relevantes de `game.log.txt` si el juego muestra errores.
- Explica los pasos para reproducir el problema.

## Sugerir mejoras

- Abre un issue con el formulario **Sugerencia de mejora**.
- Indica si la idea es para ETS2, ATS, los dos juegos o los scripts del repositorio.

## Preparar el entorno

Solo necesitas Python 3.9+ y Git. No hace falta instalar librerías externas.

```bash
git clone https://github.com/jpscalero/ets2-antigravity-engines-extreme.git
cd ets2-antigravity-engines-extreme
python -m unittest discover -s tests -v
python scripts/validate.py
```

## Hacer cambios

1. Haz un fork del repositorio y crea una rama para tu cambio.
2. Edita `scripts/mod_spec.py` para listas de camiones, rangos de potencia o la plantilla del motor. No edites los `.sii` generados a mano.
3. Ejecuta `python scripts/generator.py` para regenerar los archivos de motor.
4. Actualiza `README.md`, `README.es.md`, `docs/COMPATIBILITY.md` y `docs/COMPATIBILITY.es.md` si añades, quitas o renombras un camión.
5. Ejecuta todas las comprobaciones antes de hacer commit:

   ```bash
   python -m unittest discover -s tests -v
   python scripts/validate.py
   python scripts/packer.py
   python scripts/validate.py --packages
   ```

6. No subas archivos `.scs`. Git los ignora y el workflow de release los crea.
7. Abre un pull request y completa la lista del formulario.

## Estilo de código

- Python: 4 espacios, nombres claros, sin librerías externas.
- `scripts/mod_spec.py` debe seguir siendo la fuente única de verdad.
- Deja que el generador escriba los archivos de motor. Los finales de línea los controla `.gitattributes`.
- Actualiza `CHANGELOG.md` y `CHANGELOG.es.md` para cambios visibles.

## Compatibilidad

- Los cambios deben seguir siendo compatibles con **ETS2 v1.58+** y **ATS v1.58+**.
- Los nombres internos de camión deben coincidir con los archivos del juego. Consulta [docs/COMPATIBILITY.es.md](docs/COMPATIBILITY.es.md).

## Idioma

La documentación del proyecto está en inglés y en español. Si cambias un documento, actualiza también su versión en el otro idioma.

---
*¡Feliz modding!*
