import argparse
import logging
import os
import re
import sys
from decimal import Decimal

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

import mod_spec  # noqa: E402

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger("Power_Extreme_Money_Generator")

BASE_DIR = mod_spec.REPO_ROOT


def normalize_text(text):
    """Return text with LF line endings and a single trailing newline."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if not text.endswith("\n"):
        text += "\n"
    return text


def read_template(game, base_dir=BASE_DIR):
    """Read the stock economy template for one game."""
    rel_path = mod_spec.MONEY_GAMES[game]["template"]
    with open(os.path.join(base_dir, rel_path), encoding="utf-8-sig") as f:
        return normalize_text(f.read())


def render_economy(template_text, game):
    """Return the economy_data.sii text with income values multiplied by x44.8."""
    stock = mod_spec.MONEY_STOCK[game]
    lines = normalize_text(template_text).splitlines()
    counts = {key: 0 for key in mod_spec.MONEY_COEFFS}
    output = []

    for line in lines:
        replaced = False
        for key in mod_spec.MONEY_COEFFS:
            pattern = re.compile(
                rf"^(\s*{re.escape(key)}\s*:\s*)([0-9]+(?:\.[0-9]+)?)(.*)$"
            )
            match = pattern.match(line)
            if not match:
                continue
            if Decimal(match.group(2)) != Decimal(stock[key]):
                raise ValueError(
                    f"{game}: stock value for {key} is {match.group(2)},"
                    f" expected {stock[key]}"
                )
            new_value = mod_spec.scaled_value(stock[key])
            output.append(match.group(1) + new_value + match.group(3))
            counts[key] += 1
            replaced = True
            break
        if not replaced:
            output.append(line)

    wrong = {key: count for key, count in counts.items() if count != 1}
    if wrong:
        raise ValueError(f"{game}: each income key must appear once: {counts}")

    return "\n".join(output) + "\n"


def generate_game(game, base_dir=BASE_DIR):
    """Write def/economy_data.sii for one game. Return the file count."""
    template_text = read_template(game, base_dir=base_dir)
    content = render_economy(template_text, game)
    source_dir = mod_spec.MONEY_GAMES[game]["source_dir"]
    target_dir = os.path.join(base_dir, source_dir, "def")
    os.makedirs(target_dir, exist_ok=True)
    target_path = os.path.join(target_dir, "economy_data.sii")
    with open(target_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    logger.info(f"[{game.upper()}] Generated def/economy_data.sii (x{mod_spec.MONEY_MULTIPLIER}).")
    return 1


def main():
    parser = argparse.ArgumentParser(
        description="Generate the Power Extreme Money x44.8 economy files."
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

    games = list(mod_spec.MONEY_GAMES) if args.game == "all" else [args.game]
    for game in games:
        generate_game(game, base_dir=args.root)


if __name__ == "__main__":
    main()
