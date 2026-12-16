# 💰 Power Extreme Money x44.8

[🇬🇧 English](MONEY.md) · **🇪🇸 Español**

Power Extreme Money x44.8 es un mod complementario para **Euro Truck Simulator 2** y **American Truck Simulator** (v1.58+). Multiplica por **44,8** las ganancias de los trabajos y mantiene igual el resto de la economía. El multiplicador x44.8 es un 60 % más que la versión x28 anterior.

---

## 📦 Paquetes

| Juego | Paquete | Carpeta de instalación |
| --- | --- | --- |
| Euro Truck Simulator 2 | `Power_Extreme_Money_x44.8_ETS2_v1.1.scs` | `Documents/Euro Truck Simulator 2/mod` |
| American Truck Simulator | `Power_Extreme_Money_x44.8_ATS_v1.1.scs` | `Documents/American Truck Simulator/mod` |

Descárgalos en la [última release](https://github.com/jpscalero/power-extreme-engines/releases) o créalos con los scripts.

---

## ✨ Qué cambia el mod

El mod reemplaza `def/economy_data.sii` con el archivo de economía nativo del juego. Solo estos cinco valores de ingreso se multiplican por 44,8:

| Campo | Qué paga | ETS2 original | ETS2 x44.8 | ATS original | ATS x44.8 |
| --- | --- | ---: | ---: | ---: | ---: |
| `fixed_revenue` | Parte fija de cada trabajo | 600 | 26.880 | 600 | 26.880 |
| `revenue_coef_per_km` | Mercado de fletes y trabajos online/externos | 0,9 | 40,32 | 0,9 | 40,32 |
| `cargo_market_revenue_coef_per_km` | Mercado de carga (tráiler propio) | 1,0 | 44,8 | 1,0 | 44,8 |
| `driver_revenue_coef_per_km` | Trabajos rápidos y conductores contratados (fletes/rápidos) | 0,67 | 30,016 | 0,67 | 30,016 |
| `driver_cargo_market_revenue_coef_per_km` | Conductores contratados (mercado de carga) | 0,70 | 31,36 | 0,77 | 34,496 |

El resto del archivo de economía es idéntico al archivo original de cada juego (moneda, zona horaria, combustible, multas, experiencia, ventanas de entrega, garajes, préstamos, etc.).

### Trabajos incluidos

- **Mercado de fletes:** pago por km x44.8 y parte fija x44.8.
- **Mercado de carga (tráiler propio):** pago por km x44.8 y parte fija x44.8.
- **Trabajos rápidos:** pago por km x44.8 y parte fija x44.8.
- **Conductores contratados:** coeficiente de ingreso x44.8 para trabajos tipo flete y de mercado de carga.

### Qué NO cambia el mod

- Precio del combustible, consumo, AdBlue ni notas de combustible.
- Multas, peajes, ferris/trenes, daños de carga ni multa por abandonar trabajo.
- Precios de camiones, tráilers, garajes o mejoras; préstamos e intereses.
- Experiencia, bonos de habilidad, bono por nivel ni bonos de aparcamiento.
- Dinero inicial, mapa, cargas, camiones, tráilers ni empresas.
- Los gastos no se multiplican. Solo se multiplican los ingresos por 44,8.

Así el multiplicador es exacto: un trabajo que sin el mod paga X, con el mod paga 44,8 × X.

---

## 📥 Instalación

1. Cierra el juego.
2. Copia el paquete de tu juego en su carpeta `mod`:
   - ETS2: `Documents\Euro Truck Simulator 2\mod`
   - ATS: `Documents\American Truck Simulator\mod`
3. Inicia el juego y abre el **Gestor de Mods**.
4. Busca **Power Extreme Money x44.8** y pásalo a la lista de mods activos de la derecha.
5. Confirma los cambios y carga tu perfil.
6. Abre el mercado de trabajo o el Mercado de fletes. Los precios ya muestran el valor x44.8.

### Notas importantes

- **Usa solo un mod de economía a la vez.** ETS2 y ATS cargan un solo archivo `def/economy_data.sii`. Si otro mod de economía está activo, coloca **Power Extreme Money x44.8** por encima. No combines dos multiplicadores.
- **No requiere DLC.** El mod solo usa datos de economía del juego base.
- **Seguro para perfiles existentes.** No modifica partidas guardadas ni archivos de perfil.
- Las ofertas que ya están en el mercado actualizan su precio al cargar el mod.
- El mod es independiente de **Power Extreme Engines**. Puedes usar uno o los dos a la vez.

---

## 🧪 Compatibilidad

- Euro Truck Simulator 2 v1.58+.
- American Truck Simulator v1.58+.
- Cada paquete contiene solo los archivos de su juego. No uses el paquete de ETS2 en ATS ni al revés.
- Tras una actualización grande del juego, SCS Software puede añadir o cambiar campos en `def/economy_data.sii`. El validador y el generador ayudan a actualizar el mod con el archivo nuevo del juego (ver abajo).

---

## 🛠 Compilar, probar y validar

```bash
# Regenerar los dos archivos economy_data.sii desde las plantillas originales
python scripts/money_generator.py

# Ejecutar todas las pruebas unitarias
python -m unittest discover -s tests -v

# Validar el código fuente (motores + Money x44.8)
python scripts/validate.py

# Crear los cuatro paquetes .scs (motores + Money x44.8)
python scripts/packer.py

# Crear solo los dos paquetes de Money x44.8
python scripts/packer.py --mod money

# Validar los paquetes creados
python scripts/validate.py --packages
```

Actualizar tras un parche del juego:

1. Extrae `def/economy_data.sii` del nuevo `def.scs` de cada juego.
2. Sustituye `money_templates/economy_data_ats.sii` (ATS) o `money_templates/economy_data_ets2.sii` (ETS2) por el archivo original limpio.
3. Actualiza los valores originales en `MONEY_STOCK` dentro de `scripts/mod_spec.py` si SCS los cambió.
4. Ejecuta `python scripts/money_generator.py`, las pruebas y el validador.

---

## 📂 Archivos

| Ruta | Función |
| --- | --- |
| `money_templates/economy_data_ets2.sii` | Plantilla de economía original de ETS2 |
| `money_templates/economy_data_ats.sii` | Plantilla de economía original de ATS (extraída de `def.scs` de ATS 1.58) |
| `money_files/def/economy_data.sii` | Archivo del mod para ETS2 (x44.8) |
| `money_files_ats/def/economy_data.sii` | Archivo del mod para ATS (x44.8) |
| `money_mod/manifest.sii` | Metadatos del mod (`category[]: "other"`, versión 1.1) |
| `money_mod/description.txt` | Descripción dentro del juego (EN/ES) |
| `money_mod/mod_icon.jpg` | Icono del mod (JPEG 276x162) |
| `scripts/money_generator.py` | Aplica el multiplicador x44.8 a las plantillas originales |

---

## 🔧 Solución de problemas

| Problema | Qué revisar |
| --- | --- |
| El mod no aparece en el Gestor de Mods | El archivo debe estar en la carpeta `mod` correcta y terminar en `.scs`. No lo renombres a `.zip`. |
| Los precios de trabajo se ven normales | Comprueba que el mod está activo, por encima de otros mods de economía, y recarga el perfil. |
| El juego avisa de conflicto de economía | Desactiva otros mods que reemplacen `def/economy_data.sii`. Solo uno puede funcionar. |
| Errores del juego | Abre `Documents\<juego>\game.log.txt` y busca `economy_data` o `Power Extreme Money`. |

---

## 🗑 Desinstalar

Abre el **Gestor de Mods**, desactiva el mod, confirma, cierra el juego y borra el archivo `.scs` de la carpeta `mod`. Los precios vuelven a los valores originales del juego.
