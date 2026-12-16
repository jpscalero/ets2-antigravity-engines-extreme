"""Shared specification for the Power Extreme Engines mod.

This module is the single source of truth for the engine template, truck
lists, power range and package naming. The generator, packer, validator and
tests all import from here.
"""

import os
import re
from decimal import Decimal

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST_FILE = "manifest.sii"
DESCRIPTION_FILE = "description.txt"
ICON_FILE = "mod_icon.jpg"

# Engine catalog
HP_START = 100
HP_END = 30000
HP_STEP = 50
TORQUE_PER_HP = 4.8
PRICE = 2
RPM_IDLE = 650
RPM_LIMIT = 2500
ICON = "engine_01"

# Native ETS2 trucks (internal folder name -> display name, game v1.58)
ETS2_TRUCKS = {
    "daf.2021": "DAF 2021",
    "daf.xd": "DAF XD",
    "daf.xf": "DAF XF 105",
    "daf.xf_electric": "DAF XF Electric",
    "daf.xf_euro6": "DAF XF Euro 6",
    "iveco.hiway": "Iveco Stralis Hi-Way",
    "iveco.stralis": "Iveco Stralis",
    "iveco.sway": "Iveco S-Way",
    "man.tgx": "MAN TGX",
    "man.tgx_2020": "MAN TGX 2020",
    "man.tgx_euro6": "MAN TGX Euro 6",
    "mercedes.actros": "Mercedes-Benz Actros",
    "mercedes.actros2014": "Mercedes-Benz New Actros",
    "renault.etech_t": "Renault E-Tech T",
    "renault.magnum": "Renault Magnum",
    "renault.premium": "Renault Premium",
    "renault.t": "Renault T",
    "scania.r": "Scania R",
    "scania.r_2016": "Scania R 2016",
    "scania.s_2016": "Scania S 2016",
    "scania.s_2024e": "Scania S 2024e",
    "scania.streamline": "Scania Streamline",
    "volvo.fh16": "Volvo FH16 (2009)",
    "volvo.fh16_2012": "Volvo FH16 2012",
    "volvo.fh_2021": "Volvo FH 2021",
    "volvo.fh_2024": "Volvo FH 2024",
}

# Native ATS trucks (internal folder name -> display name, game v1.58)
ATS_TRUCKS = {
    "freightliner.cascadia2019": "Freightliner Cascadia 2019",
    "freightliner.cascadia2024": "Freightliner Cascadia 2024",
    "intnational.9900i": "International 9900i",
    "intnational.lonestar": "International LoneStar",
    "intnational.lt": "International LT",
    "kenworth.t680": "Kenworth T680",
    "kenworth.t680_2022": "Kenworth T680 2022",
    "kenworth.w900": "Kenworth W900",
    "mack.anthem": "Mack Anthem",
    "mack.pinnacle": "Mack Pinnacle",
    "peterbilt.389": "Peterbilt 389",
    "peterbilt.579": "Peterbilt 579",
    "volvo.vnl": "Volvo VNL",
    "volvo.vnl2018": "Volvo VNL 2018",
    "volvo.vnl2025": "Volvo VNL 2025",
    "volvo.vnr_e": "Volvo VNR Electric",
    "westernstar.49x": "Western Star 49X",
    "westernstar.5700xe": "Western Star 5700XE",
    "westernstar.57x": "Western Star 57X",
}

GAMES = {
    "ets2": {
        "label": "Euro Truck Simulator 2",
        "short": "ETS2",
        "trucks": ETS2_TRUCKS,
        "source_dir": "mod_files",
    },
    "ats": {
        "label": "American Truck Simulator",
        "short": "ATS",
        "trucks": ATS_TRUCKS,
        "source_dir": "mod_files_ats",
    },
}

# Money x44.8 mod
MONEY_MULTIPLIER = Decimal("44.8")
MONEY_META_DIR = "money_mod"
MONEY_ROOT_FILES = ("manifest.sii", "description.txt", "mod_icon.jpg")
MONEY_ECONOMY_REL_PATH = "def/economy_data.sii"
DAMAGE_REL_PATH = "def/damage_data.sii"
MONEY_COEFFS = (
    "fixed_revenue",
    "revenue_coef_per_km",
    "cargo_market_revenue_coef_per_km",
    "driver_revenue_coef_per_km",
    "driver_cargo_market_revenue_coef_per_km",
)
MONEY_STOCK = {
    "ets2": {
        "fixed_revenue": "600",
        "revenue_coef_per_km": "0.9",
        "cargo_market_revenue_coef_per_km": "1.0",
        "driver_revenue_coef_per_km": "0.67",
        "driver_cargo_market_revenue_coef_per_km": "0.70",
    },
    "ats": {
        "fixed_revenue": "600",
        "revenue_coef_per_km": "0.9",
        "cargo_market_revenue_coef_per_km": "1.0",
        "driver_revenue_coef_per_km": "0.67",
        "driver_cargo_market_revenue_coef_per_km": "0.77",
    },
}
MONEY_GAMES = {
    "ets2": {
        "label": "Euro Truck Simulator 2",
        "short": "ETS2",
        "template": "money_templates/economy_data_ets2.sii",
        "source_dir": "money_files",
    },
    "ats": {
        "label": "American Truck Simulator",
        "short": "ATS",
        "template": "money_templates/economy_data_ats.sii",
        "source_dir": "money_files_ats",
    },
}

ENGINE_TEMPLATE = """SiiNunit
{{
accessory_engine_data : eng_{hp}.{truck}.engine
{{
\tname: "MegaPower {hp} HP"
\tprice: {price}
\tunlock: 0
\tinfo[]: "{hp} @@hp@@ ({torque} @@nm@@)"
\ticon: "{icon}"

\ttorque: {torque}
\tvolume: 16.0

\t# Custom torque curve to handle extreme power
\ttorque_curve[]: (300, 0)
\ttorque_curve[]: (440, 0.1)
\ttorque_curve[]: (1000, 1)
\ttorque_curve[]: (1500, 1)
\ttorque_curve[]: (2100, 0.7)
\ttorque_curve[]: (2500, 0)

\trpm_idle: {rpm_idle}
\trpm_limit: {rpm_limit}
\trpm_limit_neutral: {rpm_limit}
\trpm_range_low_gear: (1000, 1500)
\trpm_range_high_gear: (1100, 1500)
\trpm_range_power: (1000, 1500)
\trpm_range_engine_brake: (1500, 2500)
\tengine_brake: 2.0
\tresistance_torque: 250

@include "sound.sui"
}}
}}
"""


def horsepowers():
    """Return every engine horsepower value, from HP_START to HP_END."""
    return list(range(HP_START, HP_END + HP_STEP, HP_STEP))


def torque_for(hp):
    """Return the engine torque in Nm for a horsepower value."""
    return int(hp * TORQUE_PER_HP)


def render_engine(truck, hp):
    """Return the SII text (LF line endings) for one engine file."""
    return ENGINE_TEMPLATE.format(
        hp=hp,
        truck=truck,
        torque=torque_for(hp),
        price=PRICE,
        icon=ICON,
        rpm_idle=RPM_IDLE,
        rpm_limit=RPM_LIMIT,
    )


def engine_rel_path(truck, hp):
    """Return the archive-relative path for one engine file."""
    return f"def/vehicle/truck/{truck}/engine/eng_{hp}.sii"


def mod_filename(game, version):
    """Return the package filename for a game and mod version."""
    return f"Power_Extreme_Engines_{GAMES[game]['short']}_v{version}.scs"


def money_mod_filename(game, version):
    """Return the Money x44.8 package filename for a game and mod version."""
    return f"Power_Extreme_Money_x44.8_{MONEY_GAMES[game]['short']}_v{version}.scs"


def scaled_value(stock_token):
    """Return the stock numeric token multiplied by MONEY_MULTIPLIER."""
    value = Decimal(stock_token) * Decimal(MONEY_MULTIPLIER)
    text = format(value.normalize(), "f")
    if "." in stock_token and "." not in text:
        text += ".0"
    return text


def expected_money_values(game):
    """Return the expected money data values for one game."""
    return {
        key: scaled_value(stock)
        for key, stock in MONEY_STOCK[game].items()
    }


def read_version(base_dir=REPO_ROOT):
    """Read package_version from manifest.sii."""
    manifest_path = os.path.join(base_dir, MANIFEST_FILE)
    with open(manifest_path, encoding="utf-8") as f:
        text = f.read()
    match = re.search(r'package_version:\s*"([^"]+)"', text)
    if not match:
        raise ValueError(f"package_version not found in {manifest_path}")
    return match.group(1)
