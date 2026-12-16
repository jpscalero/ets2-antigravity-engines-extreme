# 🚀 Power Extreme Engines System v1.1

![Banner](banner.png)

[🇬🇧 English](README.md) · **🇪🇸 Español**

[![Release](https://img.shields.io/github/v/release/jpscalero/ets2-antigravity-engines-extreme?sort=semver)](https://github.com/jpscalero/ets2-antigravity-engines-extreme/releases)
[![CI](https://github.com/jpscalero/ets2-antigravity-engines-extreme/actions/workflows/ci.yml/badge.svg)](https://github.com/jpscalero/ets2-antigravity-engines-extreme/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![Wiki](https://img.shields.io/badge/docs-GitHub%20Wiki-blue.svg)](https://github.com/jpscalero/ets2-antigravity-engines-extreme/wiki)

Suite de motores de alto rendimiento para **Euro Truck Simulator 2** y **American Truck Simulator** (v1.58+). Añade 599 motores por camión, de 100 HP a 30.000 HP en pasos de 50 HP.

---

## 📦 Paquetes

| Juego | Paquete | Camiones | Motores | Carpeta de instalación |
| --- | --- | ---: | ---: | --- |
| Euro Truck Simulator 2 | `Antigravity_Extreme_Engines_ETS2_v1.1.scs` | 26 | 15.574 | `Documents/Euro Truck Simulator 2/mod` |
| American Truck Simulator | `Antigravity_Extreme_Engines_ATS_v1.1.scs` | 19 | 11.381 | `Documents/American Truck Simulator/mod` |

Descarga los paquetes en la [última release](https://github.com/jpscalero/ets2-antigravity-engines-extreme/releases) o créalos con los scripts.

---

## ✨ Características

- **Catálogo masivo:** 599 motores (de 100 HP a 30.000 HP, paso de 50 HP) para cada camión compatible.
- **Curva de par estable:** `torque_curve` personalizada que limita la potencia a muy bajas RPM para reducir saltos de salida y patinaje.
- **Nombres internos correctos:** cada motor usa el nombre interno real del camión (`eng_<hp>.<truck>.engine`).
- **Sonidos originales:** cada motor incluye el `sound.sui` del propio camión.
- **Dos juegos, dos paquetes:** ETS2 y ATS usan carpetas de origen y archivos `.scs` separados.
- **Controles automáticos:** especificación compartida, generador, empaquetador, validador, pruebas unitarias y CI con GitHub Actions.

### Resumen técnico

| Parámetro | Valor |
| --- | --- |
| Rango de potencia | 100 HP – 30.000 HP |
| Paso de potencia | 50 HP |
| Par motor | 4,8 Nm por HP (30.000 HP = 144.000 Nm) |
| Ralentí / límite RPM | 650 / 2500 RPM |
| Precio | 2 |
| Icono | `engine_01` |
| Plantilla del motor | `scripts/mod_spec.py` |

---

## 🚛 Camiones compatibles

### Euro Truck Simulator 2 (26)

| Marca | Camión | Carpeta interna |
| --- | --- | --- |
| DAF | DAF 2021 | `daf.2021` |
| DAF | DAF XD | `daf.xd` |
| DAF | DAF XF 105 | `daf.xf` |
| DAF | DAF XF Electric | `daf.xf_electric` |
| DAF | DAF XF Euro 6 | `daf.xf_euro6` |
| Iveco | Stralis Hi-Way | `iveco.hiway` |
| Iveco | Stralis | `iveco.stralis` |
| Iveco | S-Way | `iveco.sway` |
| MAN | TGX | `man.tgx` |
| MAN | TGX 2020 | `man.tgx_2020` |
| MAN | TGX Euro 6 | `man.tgx_euro6` |
| Mercedes-Benz | Actros | `mercedes.actros` |
| Mercedes-Benz | New Actros | `mercedes.actros2014` |
| Renault | E-Tech T | `renault.etech_t` |
| Renault | Magnum | `renault.magnum` |
| Renault | Premium | `renault.premium` |
| Renault | T | `renault.t` |
| Scania | R | `scania.r` |
| Scania | R 2016 | `scania.r_2016` |
| Scania | S 2016 | `scania.s_2016` |
| Scania | S 2024e | `scania.s_2024e` |
| Scania | Streamline | `scania.streamline` |
| Volvo | FH16 (2009) | `volvo.fh16` |
| Volvo | FH16 2012 | `volvo.fh16_2012` |
| Volvo | FH 2021 | `volvo.fh_2021` |
| Volvo | FH 2024 | `volvo.fh_2024` |

### American Truck Simulator (19)

| Marca | Camión | Carpeta interna |
| --- | --- | --- |
| Freightliner | Cascadia 2019 | `freightliner.cascadia2019` |
| Freightliner | Cascadia 2024 | `freightliner.cascadia2024` |
| International | 9900i | `intnational.9900i` |
| International | LoneStar | `intnational.lonestar` |
| International | LT | `intnational.lt` |
| Kenworth | T680 | `kenworth.t680` |
| Kenworth | T680 2022 | `kenworth.t680_2022` |
| Kenworth | W900 | `kenworth.w900` |
| Mack | Anthem | `mack.anthem` |
| Mack | Pinnacle | `mack.pinnacle` |
| Peterbilt | 389 | `peterbilt.389` |
| Peterbilt | 579 | `peterbilt.579` |
| Volvo | VNL | `volvo.vnl` |
| Volvo | VNL 2018 | `volvo.vnl2018` |
| Volvo | VNL 2025 | `volvo.vnl2025` |
| Volvo | VNR Electric | `volvo.vnr_e` |
| Western Star | 49X | `westernstar.49x` |
| Western Star | 5700XE | `westernstar.5700xe` |
| Western Star | 57X | `westernstar.57x` |

Consulta [docs/COMPATIBILITY.es.md](docs/COMPATIBILITY.es.md) para la tabla completa con las carpetas de motores y notas.

---

## 📥 Instalación

1. Descarga el archivo `.scs` de tu juego en la página de [Releases](https://github.com/jpscalero/ets2-antigravity-engines-extreme/releases).
2. Cópialo en la carpeta `mod` de tu juego:
   - **ETS2:** `Documents/Euro Truck Simulator 2/mod`
   - **ATS:** `Documents/American Truck Simulator/mod`
3. Inicia el juego y abre el **Gestor de Mods**.
4. Activa el mod y confirma los cambios.
5. Compra o mejora un camión y elige cualquier motor **MegaPower** en la lista de motores.

Más detalles y solución de problemas: [docs/INSTALL.es.md](docs/INSTALL.es.md).

---

## 🛠 Compilar, probar y validar

No hacen falta librerías externas de Python. Basta con Python 3.9 o superior.

```bash
# 1. Regenerar todos los archivos .sii de ETS2 y ATS
python scripts/generator.py

# 2. Ejecutar las pruebas unitarias
python -m unittest discover -s tests -v

# 3. Validar el código fuente (manifiesto, camiones, 26.955 motores)
python scripts/validate.py

# 4. Crear los dos paquetes .scs
python scripts/packer.py

# 5. Validar los paquetes creados
python scripts/validate.py --packages
```

Opciones útiles:

| Comando | Función |
| --- | --- |
| `python scripts/generator.py --game ets2` | Regenerar solo los archivos de ETS2 |
| `python scripts/generator.py --game ats` | Regenerar solo los archivos de ATS |
| `python scripts/packer.py --output-dir dist` | Escribir los `.scs` en `dist/` |
| `python scripts/validate.py --game ats --packages` | Validar solo ATS y su paquete |

Más detalles: [docs/DEVELOPMENT.es.md](docs/DEVELOPMENT.es.md).

---

## 📂 Estructura del repositorio

```text
.
├── .github/
│   ├── ISSUE_TEMPLATE/          # Formularios de error y sugerencias (EN/ES)
│   ├── workflows/ci.yml         # Pruebas, comprobación del generador y validación
│   ├── workflows/release.yml    # Crea y publica los dos .scs con cada tag
│   ├── dependabot.yml           # Actualizaciones semanales de GitHub Actions
│   └── pull_request_template.md
├── docs/
│   ├── COMPATIBILITY.md / COMPATIBILITY.es.md
│   ├── DEVELOPMENT.md / DEVELOPMENT.es.md
│   ├── INSTALL.md / INSTALL.es.md
│   └── WIKI.md / WIKI.es.md
├── mod_files/                   # Fuente ETS2: def/vehicle/truck/<truck>/engine/*.sii
├── mod_files_ats/               # Fuente ATS: def/vehicle/truck/<truck>/engine/*.sii
├── scripts/
│   ├── mod_spec.py              # Fuente única: camiones, rango, plantilla
│   ├── generator.py             # Escribe los archivos de motor
│   ├── packer.py                # Crea los paquetes .scs
│   └── validate.py              # Comprueba manifiesto, fuentes y paquetes
├── tests/
│   └── test_mod.py              # Pruebas unitarias (unittest)
├── CHANGELOG.md / CHANGELOG.es.md
├── CODE_OF_CONDUCT.md / CODE_OF_CONDUCT.es.md
├── CONTRIBUTING.md / CONTRIBUTING.es.md
├── LICENSE
├── README.md / README.es.md
├── SECURITY.md / SECURITY.es.md
├── manifest.sii                 # Versión y metadatos del paquete
├── description.txt              # Descripción del juego (EN/ES)
└── mod_icon.png
```

---

## 📚 Documentación / Documentation

- [Wiki de GitHub](https://github.com/jpscalero/ets2-antigravity-engines-extreme/wiki) (English + Español)
- [Guía de instalación](docs/INSTALL.es.md) · [Installation guide](docs/INSTALL.md)
- [Lista de compatibilidad](docs/COMPATIBILITY.es.md) · [Compatibility list](docs/COMPATIBILITY.md)
- [Desarrollo y publicación](docs/DEVELOPMENT.es.md) · [Development and release workflow](docs/DEVELOPMENT.md)
- [Wiki técnica](docs/WIKI.es.md) · [Technical wiki](docs/WIKI.md)
- [Cambios](CHANGELOG.es.md) · [Changelog](CHANGELOG.md)
- [Contribuir](CONTRIBUTING.es.md) · [Contributing](CONTRIBUTING.md)
- [Seguridad](SECURITY.es.md) · [Security policy](SECURITY.md)
- [Código de conducta](CODE_OF_CONDUCT.es.md) · [Code of Conduct](CODE_OF_CONDUCT.md)
- [README en inglés](README.md)

## ⚖ Licencia

Este proyecto usa la **Licencia MIT**. Consulta [LICENSE](LICENSE).

Desarrollado por [jpscalero](https://github.com/jpscalero).
