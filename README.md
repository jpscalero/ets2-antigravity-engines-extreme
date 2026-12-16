# 🚀 Power Extreme Engines System v1.1

![Banner](banner.png)

## 🌐 Overview / Visión General
Professional high-performance engine suite for **Euro Truck Simulator 2** and **American Truck Simulator** (v1.58+). The mod adds 599 engines per truck, ranging from 100 HP to 30,000 HP.

---

### 🇬🇧 English Description

#### ✨ Features
- **Massive Catalog**: 599 unique engine configurations per truck.
- **Extreme Power Range**: From 100 HP to 30,000 HP in 50 HP increments.
- **Stability Protocol**: Custom torque curves (`torque_curve`) to prevent physics glitches and truck instability at extreme power levels.
- **ETS2 Support**: 26 native ETS2 trucks.
- **ATS Support**: 19 native ATS trucks.
- **Original Sounds**: Every engine uses the truck's original sound set (`sound.sui`).
- **Premium Branding**: Custom high-definition assets and professional internal naming convention.

#### 🛠 Technical Specifications
- **Base Torque**: 4.8 Nm per HP.
- **RPM Management**: Idle 650 RPM, limit 2500 RPM.
- **Price**: 2 (all engines).
- **Automation Ready**: Includes Python scripts for regeneration and automated packing.

#### 📥 Installation
1. Download the SCS package for your game from the releases (or build it with `python scripts/packer.py`).
2. Place it in the mod folder of your game:
   - ETS2: `Documents/Euro Truck Simulator 2/mod`
   - ATS: `Documents/American Truck Simulator/mod`
3. Activate it in the Mod Manager.

---

### 🇪🇸 Descripción en Español

#### ✨ Características
- **Catálogo Masivo**: 599 configuraciones de motores por camión.
- **Rango de Potencia Extremo**: Desde 100 HP hasta 30,000 HP en incrementos de 50 HP.
- **Protocolo de Estabilidad**: Curvas de par motor (`torque_curve`) personalizadas para evitar fallos físicos e inestabilidad a niveles de potencia extremos.
- **Soporte ETS2**: 26 camiones nativos de ETS2.
- **Soporte ATS**: 19 camiones nativos de ATS.
- **Sonidos Originales**: Cada motor usa el sonido original del camión (`sound.sui`).
- **Marca Premium**: Activos de alta definición y nomenclatura interna profesional.

#### 🛠 Especificaciones Técnicas
- **Par Motor Base**: 4.8 Nm por cada HP.
- **Gestión de RPM**: Ralentí 650 RPM, límite 2500 RPM.
- **Precio**: 2 (todos los motores).
- **Listo para Automatización**: Incluye scripts Python para regeneración y empaquetado.

#### 📥 Instalación
1. Descarga el paquete SCS de tu juego desde los lanzamientos (o créalo con `python scripts/packer.py`).
2. Colócalo en la carpeta de mods de tu juego:
   - ETS2: `Documentos/Euro Truck Simulator 2/mod`
   - ATS: `Documentos/American Truck Simulator/mod`
3. Actívalo en el Gestor de Mods.

---

## 📂 Repository Structure
- `/mod_files`: Raw source files for ETS2 (SCS structure).
- `/mod_files_ats`: Raw source files for ATS (SCS structure).
- `/scripts/generator.py`: Regenerates the engine files for both games.
- `/scripts/packer.py`: Builds the ETS2 and ATS `.scs` packages.
- `manifest.sii`: Mod configuration.
- `description.txt`: In-game description.

## ⚖ License
This project is licensed under the **MIT License**. Feel free to use, modify, and distribute, provided you give credit to the original author.

---
**Developed with precision by [jpscalero](https://github.com/jpscalero)**
