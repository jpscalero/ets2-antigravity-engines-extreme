# 📘 Motores Power Extreme Engines - Wiki técnica

[🇬🇧 English](WIKI.md) · **🇪🇸 Español**

Bienvenido a la documentación técnica oficial de la suite Power Extreme Engines.

Documentos relacionados: [Instalación](INSTALL.es.md) · [Compatibilidad](COMPATIBILITY.es.md) · [Desarrollo](DEVELOPMENT.es.md).

## 🔬 Física y curvas de par motor
Uno de los principales retos de los mods de alta potencia en ETS2/ATS es el "salto de salida" o el "patinado infinito" causado por la física del motor Prism3D cuando recibe un par enorme a bajas RPM.

### Protocolo de estabilidad
Nuestros motores usan una `torque_curve` especial que amortigua la potencia a bajas RPM:

| RPM | Factor de par | Función |
| ---: | ---: | --- |
| 300 | 0.0 | Arranque suave |
| 440 | 0.1 | Amortiguación a bajas RPM |
| 1000 | 1.0 | Empieza el par máximo |
| 1500 | 1.0 | Termina el par máximo |
| 2100 | 0.7 | Caída a altas RPM |
| 2500 | 0.0 | Límite de revoluciones |

Otros valores del motor:

| Atributo | Valor |
| --- | --- |
| `torque` | `int(hp * 4.8)` |
| `volume` | `16.0` |
| `rpm_idle` | `650` |
| `rpm_limit` / `rpm_limit_neutral` | `2500` |
| `rpm_range_power` | `(1000, 1500)` |
| `rpm_range_engine_brake` | `(1500, 2500)` |
| `engine_brake` | `2.0` |
| `resistance_torque` | `250` |
| `price` | `2` |
| `unlock` | `0` (disponible desde el nivel 1) |
| `icon` | `engine_01` |
| Sonido | `@include "sound.sui"` (sonido original del camión) |

### Cálculo del par motor
Usamos una relación estandarizada de **4,8 Nm por HP**.
*Ejemplo: 30.000 HP = 144.000 Nm.*

## 🔧 Formato de archivo SII

Cada motor está en `def/vehicle/truck/<truck>/engine/eng_<hp>.sii` y tiene este aspecto:

```text
SiiNunit
{
accessory_engine_data : eng_30000.kenworth.w900.engine
{
	name: "MegaPower 30000 HP"
	price: 2
	unlock: 0
	info[]: "30000 @@hp@@ (144000 @@nm@@)"
	icon: "engine_01"

	torque: 144000
	volume: 16.0
	...
@include "sound.sui"
}
}
```

Reglas que comprueba `scripts/validate.py`:

- La carpeta debe ser el nombre interno real del camión.
- La unidad debe llamarse `eng_<hp>.<truck>.engine`.
- `torque` debe ser igual a `int(hp * 4.8)`.
- `unlock` debe ser `0` para que todos los motores estén disponibles desde el nivel 1.
- Debe incluir `@include "sound.sui"` en la columna 0 (sin tabulador ni espacios antes de `@include`).
- Las llaves deben estar equilibradas y el archivo debe coincidir con la plantilla del generador.

### Motores de serie (ATS)
El árbol de fuentes de ATS incluye también los 177 archivos de motor de serie de los 19 camiones de ATS. Vienen de ATS 1.62.2.2 y solo cambian `unlock` a `0`; el nombre, el precio, el par, el sonido y las curvas no cambian. El validador comprueba que cada motor de serie tiene `unlock: 0` en las fuentes y en el paquete. Los motores de serie de ETS2 no se cambian.

## 🚛 Compatibilidad de camiones
Cada motor va en la carpeta `def/vehicle/truck/<truck>/engine/` del camión y usa su `sound.sui` original.

### Camiones ETS2 (26):
- DAF: `daf.2021`, `daf.xd`, `daf.xf`, `daf.xf_electric`, `daf.xf_euro6`
- Iveco: `iveco.hiway`, `iveco.stralis`, `iveco.sway`
- MAN: `man.tgx`, `man.tgx_2020`, `man.tgx_euro6`
- Mercedes-Benz: `mercedes.actros`, `mercedes.actros2014`
- Renault: `renault.etech_t`, `renault.magnum`, `renault.premium`, `renault.t`
- Scania: `scania.r`, `scania.r_2016`, `scania.s_2016`, `scania.s_2024e`, `scania.streamline`
- Volvo: `volvo.fh16`, `volvo.fh16_2012`, `volvo.fh_2021`, `volvo.fh_2024`

### Camiones ATS (19):
- Freightliner: `freightliner.cascadia2019`, `freightliner.cascadia2024`
- International: `intnational.9900i`, `intnational.lonestar`, `intnational.lt`
- Kenworth: `kenworth.t680`, `kenworth.t680_2022`, `kenworth.w900`
- Mack: `mack.anthem`, `mack.pinnacle`
- Peterbilt: `peterbilt.389`, `peterbilt.579`
- Volvo: `volvo.vnl`, `volvo.vnl2018`, `volvo.vnl2025`, `volvo.vnr_e`
- Western Star: `westernstar.49x`, `westernstar.5700xe`, `westernstar.57x`

Consulta [COMPATIBILITY.es.md](COMPATIBILITY.es.md) para las tablas completas con carpetas de motor.

## 🛠 Scripts de automatización
Hay tres scripts en `/scripts`:

1. **`generator.py`**: reconstruye todos los `.sii` de motor para ETS2 (`mod_files`) y ATS (`mod_files_ats`) desde `mod_spec.py`.
2. **`packer.py`**: comprime las carpetas de origen en archivos `.scs` listos para el juego. La versión sale de `manifest.sii`.
3. **`validate.py`**: comprueba el manifiesto, las fuentes y, con `--packages`, los `.scs` creados.

---
*Para más ayuda, abre un issue en el repositorio principal.*
