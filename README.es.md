# 🚀 Power Extreme Engines System v1.1

![Banner](banner.png)

[🇬🇧 English](README.md) · **🇪🇸 Español**

[![Release](https://img.shields.io/github/v/release/jpscalero/power-extreme-engines?sort=semver)](https://github.com/jpscalero/power-extreme-engines/releases)
[![CI](https://github.com/jpscalero/power-extreme-engines/actions/workflows/ci.yml/badge.svg)](https://github.com/jpscalero/power-extreme-engines/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![Wiki](https://img.shields.io/badge/docs-GitHub%20Wiki-blue.svg)](https://github.com/jpscalero/power-extreme-engines/wiki)

Suite de motores de alto rendimiento para **Euro Truck Simulator 2** y **American Truck Simulator** (v1.58+). Añade 599 motores por camión, de 100 HP a 30.000 HP en pasos de 50 HP.

El mismo repositorio incluye el mod complementario **Power Extreme Money x44.8**, que multiplica por 44.8 todas las ganancias de los trabajos en los dos juegos.

---

## 📦 Paquetes

| Juego | Paquete | Camiones | Motores | Carpeta de instalación |
| --- | --- | ---: | ---: | --- |
| Euro Truck Simulator 2 | `Power_Extreme_Engines_ETS2_v1.1.scs` | 26 | 15.574 | `Documents/Euro Truck Simulator 2/mod` |
| American Truck Simulator | `Power_Extreme_Engines_ATS_v1.1.scs` | 19 | 11.381 + 177 de serie | `Documents/American Truck Simulator/mod` |

Descarga los paquetes en la [última release](https://github.com/jpscalero/power-extreme-engines/releases) o créalos con los scripts.

### 💰 Mod complementario Money x44.8

| Juego | Paquete | Efecto | Carpeta de instalación |
| --- | --- | --- | --- |
| Euro Truck Simulator 2 | `Power_Extreme_Money_x44.8_ETS2_v1.1.scs` | Ganancias x44.8 | `Documents/Euro Truck Simulator 2/mod` |
| American Truck Simulator | `Power_Extreme_Money_x44.8_ATS_v1.1.scs` | Ganancias x44.8 | `Documents/American Truck Simulator/mod` |

Multiplica por 44.8 la parte fija y todos los coeficientes de ingreso del Mercado de fletes, Mercado de carga, Trabajos rápidos y conductores contratados. Gastos, multas, XP y dinero inicial no cambian. Detalles: [docs/MONEY.es.md](docs/MONEY.es.md) · [docs/MONEY.md](docs/MONEY.md).

---

## ✨ Características

- **Catálogo masivo:** 599 motores (de 100 HP a 30.000 HP, paso de 50 HP) para cada camión compatible.
- **Todos los motores desde el nivel 1:** cada motor MegaPower usa `unlock: 0`. El paquete de ATS también sustituye los 177 motores de serie de los camiones con `unlock: 0`, así que toda la lista de motores está disponible desde el nivel 1.
- **Curva de par estable:** `torque_curve` personalizada que limita la potencia a muy bajas RPM para reducir saltos de salida y patinaje.
- **Nombres internos correctos:** cada motor usa el nombre interno real del camión (`eng_<hp>.<truck>.engine`).
- **Sonidos originales:** cada motor incluye el `sound.sui` del propio camión.
- **Dos juegos, dos paquetes:** ETS2 y ATS usan carpetas de origen y archivos `.scs` separados.
- **Mod complementario Money x44.8:** multiplica por 44.8 todas las ganancias de los trabajos con el archivo de economía nativo y solo cinco valores cambiados.
- **Controles automáticos:** especificación compartida, generador, empaquetador, validador, 27 pruebas unitarias y CI con GitHub Actions.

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

1. Descarga el archivo `.scs` de tu juego en la página de [Releases](https://github.com/jpscalero/power-extreme-engines/releases).
2. Cópialo en la carpeta `mod` de tu juego:
   - **ETS2:** `Documents/Euro Truck Simulator 2/mod`
   - **ATS:** `Documents/American Truck Simulator/mod`
3. Inicia el juego y abre el **Gestor de Mods**.
4. Activa el mod y confirma los cambios.
5. Compra o mejora un camión y elige cualquier motor de la lista (MegaPower o de serie). Todos están disponibles desde el nivel 1.

Más detalles y solución de problemas: [docs/INSTALL.es.md](docs/INSTALL.es.md).

---

## 🛠 Compilar, probar y validar

No hacen falta librerías externas de Python. Basta con Python 3.9 o superior.

```bash
# 1. Regenerar los archivos de motor y los dos archivos de economía de Money x44.8
python scripts/generator.py
python scripts/money_generator.py

# 2. Ejecutar las pruebas unitarias
python -m unittest discover -s tests -v

# 3. Validar el código fuente (manifiesto, camiones, 26.955 motores, Money x44.8)
python scripts/validate.py

# 4. Crear los cuatro paquetes .scs (motores + Money x44.8)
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
| `python scripts/packer.py --mod money` | Crear solo los dos paquetes de Money x44.8 |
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
│   ├── MONEY.md / MONEY.es.md
│   └── WIKI.md / WIKI.es.md
├── mod_files/                   # Fuente de motores ETS2: def/vehicle/truck/<truck>/engine/*.sii
├── mod_files_ats/               # Fuente de motores ATS: def/vehicle/truck/<truck>/engine/*.sii
├── money_files/                 # Fuente Money x44.8 ETS2: def/economy_data.sii
├── money_files_ats/             # Fuente Money x44.8 ATS: def/economy_data.sii
├── money_mod/                   # Manifiesto, descripción e icono de Money x44.8
├── money_templates/             # Plantillas originales de economy_data.sii (ETS2 + ATS)
├── scripts/
│   ├── mod_spec.py              # Fuente única: camiones, rango, plantillas y valores de Money x44.8
│   ├── generator.py             # Escribe los archivos de motor
│   ├── money_generator.py       # Escribe los archivos de economía de Money x44.8
│   ├── packer.py                # Crea los cuatro paquetes .scs
│   └── validate.py              # Comprueba manifiestos, fuentes y paquetes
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
└── mod_icon.jpg
```

---

## 📚 Documentación / Documentation

- [Wiki de GitHub](https://github.com/jpscalero/power-extreme-engines/wiki) (English + Español)
- [Guía de instalación](docs/INSTALL.es.md) · [Installation guide](docs/INSTALL.md)
- [Guía Money x44.8](docs/MONEY.es.md) · [Money x44.8 guide](docs/MONEY.md)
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
