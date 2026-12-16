import argparse
import logging
import os

# ==========================================
# ANTIGRAVITY ENGINE SYSTEMS - GENERATOR V1.1
# ==========================================

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger("Antigravity_Engine_Generator")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Native ETS2 trucks (internal folder names, 1.58)
ETS2_TRUCKS = [
    "daf.2021",
    "daf.xd",
    "daf.xf",
    "daf.xf_electric",
    "daf.xf_euro6",
    "iveco.hiway",
    "iveco.stralis",
    "iveco.sway",
    "man.tgx",
    "man.tgx_2020",
    "man.tgx_euro6",
    "mercedes.actros",
    "mercedes.actros2014",
    "renault.etech_t",
    "renault.magnum",
    "renault.premium",
    "renault.t",
    "scania.r",
    "scania.r_2016",
    "scania.s_2016",
    "scania.s_2024e",
    "scania.streamline",
    "volvo.fh16",
    "volvo.fh16_2012",
    "volvo.fh_2021",
    "volvo.fh_2024",
]

# Native ATS trucks (internal folder names, 1.58)
ATS_TRUCKS = [
    "freightliner.cascadia2019",
    "freightliner.cascadia2024",
    "intnational.9900i",
    "intnational.lonestar",
    "intnational.lt",
    "kenworth.t680",
    "kenworth.t680_2022",
    "kenworth.w900",
    "mack.anthem",
    "mack.pinnacle",
    "peterbilt.389",
    "peterbilt.579",
    "volvo.vnl",
    "volvo.vnl2018",
    "volvo.vnl2025",
    "volvo.vnr_e",
    "westernstar.49x",
    "westernstar.5700xe",
    "westernstar.57x",
]

GAMES = {
    "ets2": {"trucks": ETS2_TRUCKS, "source_dir": "mod_files"},
    "ats": {"trucks": ATS_TRUCKS, "source_dir": "mod_files_ats"},
}

ENGINE_TEMPLATE = """SiiNunit
{{
accessory_engine_data : eng_{hp}.{truck}.engine
{{
\tname: "MegaPower {hp} HP"
\tprice: 2
\tunlock: 0
\tinfo[]: "{hp} @@hp@@ ({torque} @@nm@@)"
\ticon: "engine_01"

\ttorque: {torque}
\tvolume: 16.0

\t# Custom torque curve to handle extreme power
\ttorque_curve[]: (300, 0)
\ttorque_curve[]: (440, 0.1)
\ttorque_curve[]: (1000, 1)
\ttorque_curve[]: (1500, 1)
\ttorque_curve[]: (2100, 0.7)
\ttorque_curve[]: (2500, 0)

\trpm_idle: 650
\trpm_limit: 2500
\trpm_limit_neutral: 2500
\trpm_range_low_gear: (1000, 1500)
\trpm_range_high_gear: (1100, 1500)
\trpm_range_power: (1000, 1500)
\trpm_range_engine_brake: (1500, 2500)
\tengine_brake: 2.0
\tresistance_torque: 250

\t@include "sound.sui"
}}
}}
"""


def generate_game(game):
    trucks = GAMES[game]["trucks"]
    base_dir = os.path.join(BASE_DIR, GAMES[game]["source_dir"], "def", "vehicle", "truck")
    hp_start = 100
    hp_end = 30000
    hp_step = 50

    total_files = 0

    for truck_name in trucks:
        target_dir = os.path.join(base_dir, truck_name, "engine")
        os.makedirs(target_dir, exist_ok=True)

        for hp in range(hp_start, hp_end + hp_step, hp_step):
            torque = int(hp * 4.8)  # Standardized ratio for this mod

            content = ENGINE_TEMPLATE.format(
                hp=hp,
                truck=truck_name,
                torque=torque,
            )

            file_path = os.path.join(target_dir, f"eng_{hp}.sii")
            with open(file_path, "w", encoding="utf-8", newline="\r\n") as f:
                f.write(content)
            total_files += 1

    logger.info(f"[{game.upper()}] Generated {total_files} engine files across {len(trucks)} trucks.")


def main():
    parser = argparse.ArgumentParser(description="Generate Antigravity Extreme Engines mod files.")
    parser.add_argument(
        "--game",
        choices=["ets2", "ats", "all"],
        default="all",
        help="Target game (default: all).",
    )
    args = parser.parse_args()

    games = ["ets2", "ats"] if args.game == "all" else [args.game]
    for game in games:
        generate_game(game)


if __name__ == "__main__":
    main()
