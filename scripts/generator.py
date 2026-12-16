import argparse
import logging
import os
import sys

# ==========================================
# ANTIGRAVITY ENGINE SYSTEMS - GENERATOR V1.1
# ==========================================

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

import mod_spec  # noqa: E402

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger("Antigravity_Engine_Generator")

BASE_DIR = mod_spec.REPO_ROOT


def generate_game(game, base_dir=BASE_DIR):
    """Write every engine .sii file for one game. Return the file count."""
    trucks = mod_spec.GAMES[game]["trucks"]
    source_dir = mod_spec.GAMES[game]["source_dir"]
    truck_root = os.path.join(base_dir, source_dir, "def", "vehicle", "truck")

    total_files = 0

    for truck_name in trucks:
        target_dir = os.path.join(truck_root, truck_name, "engine")
        os.makedirs(target_dir, exist_ok=True)

        for hp in mod_spec.horsepowers():
            content = mod_spec.render_engine(truck_name, hp)
            file_path = os.path.join(target_dir, f"eng_{hp}.sii")
            # Always write LF; .gitattributes enforces LF on every platform
            with open(file_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(content)
            total_files += 1

    logger.info(
        f"[{game.upper()}] Generated {total_files} engine files across {len(trucks)} trucks."
    )
    return total_files


def main():
    parser = argparse.ArgumentParser(
        description="Generate Antigravity Extreme Engines mod files."
    )
    parser.add_argument(
        "--game",
        choices=["ets2", "ats", "all"],
        default="all",
        help="Target game (default: all).",
    )
    parser.add_argument(
        "--root",
        default=BASE_DIR,
        help="Repository root folder (default: folder that contains scripts/).",
    )
    args = parser.parse_args()

    games = ["ets2", "ats"] if args.game == "all" else [args.game]
    for game in games:
        generate_game(game, base_dir=args.root)


if __name__ == "__main__":
    main()
