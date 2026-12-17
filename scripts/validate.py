"""Validate the Power Extreme Engines source trees and .scs packages."""

import argparse
import os
import re
import struct
import sys
import zipfile
from decimal import Decimal

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

import mod_spec  # noqa: E402
import money_generator  # noqa: E402

BASE_DIR = mod_spec.REPO_ROOT

# Valid values from the SCS Modding Wiki (Mod manager -> Categories to use)
VALID_CATEGORIES = {
    "truck",
    "trailer",
    "interior",
    "tuning_parts",
    "ai_traffic",
    "sound",
    "paint_job",
    "cargo_pack",
    "map",
    "ui",
    "weather_setup",
    "physics",
    "graphics",
    "models",
    "movers",
    "walkers",
    "prefabs",
    "other",
}
ICON_SIZE = (276, 162)


def jpeg_dimensions(data):
    """Return (width, height) from JPEG bytes, or None if not a JPEG."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        return None
    i = 2
    size = len(data)
    while i + 3 < size:
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker in (0xD9, 0xDA):
            break
        if marker == 0x01 or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
        if seg_len < 2:
            return None
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            if i + 9 > size:
                return None
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return (width, height)
        i += 2 + seg_len
    return None


def category_errors(text, label):
    """Check manifest category entries. Return errors."""
    errors = []
    categories = re.findall(r'category\[\]:\s*"([^"]+)"', text)
    if not categories:
        errors.append(f"{label}: category is missing")
    elif len(categories) > 2:
        errors.append(f"{label}: more than two categories are not allowed")
    for category in categories:
        if category not in VALID_CATEGORIES:
            errors.append(f'{label}: invalid category "{category}"')
    return errors


def icon_errors(data, name=mod_spec.ICON_FILE):
    """Check icon format, size and dimensions required by the Mod Manager."""
    errors = []
    if not name.lower().endswith(".jpg"):
        errors.append(f"{name}: icon must be a .jpg file")
    if len(data) > 1024 * 1024:
        errors.append(f"{name}: icon is larger than 1 MB")
    dimensions = jpeg_dimensions(data)
    if dimensions is None:
        errors.append(f"{name}: icon is not a valid JPEG file")
    elif dimensions != ICON_SIZE:
        errors.append(
            f"{name}: icon is {dimensions[0]}x{dimensions[1]},"
            f" expected {ICON_SIZE[0]}x{ICON_SIZE[1]}"
        )
    return errors


def economy_values(text):
    """Return income values and occurrence counts from an economy file."""
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    values = {}
    counts = {}
    for line in normalized.splitlines():
        for key in mod_spec.MONEY_COEFFS:
            match = re.match(
                rf"^\s*{re.escape(key)}\s*:\s*([0-9]+(?:\.[0-9]+)?)(?:\s|#|$)", line
            )
            if match:
                counts[key] = counts.get(key, 0) + 1
                values[key] = match.group(1)
    return values, counts


def money_template_errors(base_dir, game):
    """Check that the stock economy template for one game is complete."""
    errors = []
    rel_path = mod_spec.MONEY_GAMES[game]["template"]
    path = os.path.join(base_dir, rel_path)
    if not os.path.isfile(path):
        return [f"money {game}: missing template {rel_path}"]
    try:
        with open(path, encoding="utf-8-sig") as f:
            text = f.read()
    except UnicodeDecodeError:
        return [f"money {game}: template is not valid UTF-8"]
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    if "economy_data : economy.data.storage" not in normalized:
        errors.append(f"money {game}: template is missing economy_data unit")
    if normalized.count("{") != normalized.count("}"):
        errors.append(f"money {game}: template has unbalanced braces")
    values, counts = economy_values(normalized)
    for key, stock in mod_spec.MONEY_STOCK[game].items():
        if counts.get(key, 0) != 1:
            errors.append(f"money {game}: template must contain {key} exactly once")
        elif Decimal(values[key]) != Decimal(stock):
            errors.append(
                f"money {game}: template {key} is {values[key]}, expected stock {stock}"
            )
    return errors


def check_money_content(game, text, template_text):
    """Compare one economy_data.sii with the expected x44.8 output. Return errors."""
    errors = []
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    if not normalized.endswith("\n"):
        normalized += "\n"
    try:
        expected = money_generator.render_economy(template_text, game)
    except ValueError as exc:
        return [f"money {game}: {exc}"]
    if normalized != expected:
        errors.append(
            f"money {game}: economy_data.sii differs from the generator template"
        )
    if "economy_data : economy.data.storage" not in normalized:
        errors.append(f"money {game}: missing economy_data unit")
    if normalized.count("{") != normalized.count("}"):
        errors.append(f"money {game}: unbalanced braces")
    values, counts = economy_values(normalized)
    for key, expected_value in mod_spec.expected_money_values(game).items():
        if counts.get(key, 0) != 1:
            errors.append(f"money {game}: {key} must appear exactly once")
        elif Decimal(values[key]) != Decimal(expected_value):
            errors.append(
                f"money {game}: {key} is {values[key]}, expected x"
                f"{mod_spec.MONEY_MULTIPLIER} value {expected_value}"
            )
    return errors


def validate_money_source(base_dir, game):
    """Validate the Money x44.8 template and source tree for one game."""
    errors = money_template_errors(base_dir, game)
    source_dir = mod_spec.MONEY_GAMES[game]["source_dir"]
    root = os.path.join(base_dir, source_dir)
    expected_rel = mod_spec.MONEY_ECONOMY_REL_PATH
    expected_path = os.path.join(root, *expected_rel.split("/"))
    if not os.path.isdir(root):
        errors.append(f"money {game}: missing folder {source_dir}")
        return errors, {"files": 0}

    on_disk = set()
    for dirpath, _dirs, files in os.walk(root):
        for name in files:
            rel = os.path.relpath(os.path.join(dirpath, name), root).replace(
                os.sep, "/"
            )
            on_disk.add(rel)
    expected_rels = {expected_rel, mod_spec.DAMAGE_REL_PATH}
    for missing_rel in sorted(expected_rels - on_disk):
        errors.append(f"money {game}: missing {source_dir}/{missing_rel}")
    for extra in sorted(on_disk - expected_rels):
        errors.append(f"money {game}: unexpected file {source_dir}/{extra}")

    if expected_rel in on_disk:
        try:
            with open(expected_path, encoding="utf-8-sig") as f:
                text = f.read()
            template_text = money_generator.read_template(game, base_dir=base_dir)
            errors.extend(check_money_content(game, text, template_text))
        except (OSError, UnicodeDecodeError) as exc:
            errors.append(f"money {game}: cannot read economy file: {exc}")

    return errors, {"files": 1 if expected_rel in on_disk else 0}


def validate_money_metadata(base_dir, version):
    """Validate the Money x44.8 manifest and metadata files. Return errors."""
    errors = []
    meta_dir = os.path.join(base_dir, mod_spec.MONEY_META_DIR)
    manifest_path = os.path.join(meta_dir, "manifest.sii")
    if not os.path.isfile(manifest_path):
        return [f"money: missing {mod_spec.MONEY_META_DIR}/manifest.sii"]
    with open(manifest_path, encoding="utf-8") as f:
        text = f.read()

    if f'package_version: "{version}"' not in text:
        errors.append(f"money manifest.sii: version does not match {version}")
    for field in ("display_name", "author", "icon", "description_file"):
        if not re.search(rf"{field}:\s*\"[^\"]+\"", text):
            errors.append(f"money manifest.sii: {field} is missing")
    errors.extend(category_errors(text, "money manifest.sii"))

    for referenced in ("mod_icon.jpg", "description.txt"):
        if not os.path.isfile(os.path.join(meta_dir, referenced)):
            errors.append(f"money: missing {mod_spec.MONEY_META_DIR}/{referenced}")
        if referenced not in text:
            errors.append(f"money manifest.sii: {referenced} is not referenced")

    icon_path = os.path.join(meta_dir, "mod_icon.jpg")
    if os.path.isfile(icon_path):
        with open(icon_path, "rb") as f:
            errors.extend(
                icon_errors(f.read(), f"{mod_spec.MONEY_META_DIR}/mod_icon.jpg")
            )

    description_path = os.path.join(meta_dir, "description.txt")
    if os.path.isfile(description_path):
        try:
            with open(description_path, encoding="utf-8") as f:
                f.read()
        except UnicodeDecodeError:
            errors.append("money description.txt: not valid UTF-8")

    if text.count("{") != text.count("}"):
        errors.append("money manifest.sii: unbalanced braces")
    return errors


def validate_manifest(base_dir=BASE_DIR):
    """Check manifest.sii fields and referenced files. Return (errors, version)."""
    errors = []
    manifest_path = os.path.join(base_dir, mod_spec.MANIFEST_FILE)
    if not os.path.isfile(manifest_path):
        return [f"Missing {mod_spec.MANIFEST_FILE}"], None

    with open(manifest_path, encoding="utf-8") as f:
        text = f.read()

    version_match = re.search(r'package_version:\s*"([^"]+)"', text)
    version = version_match.group(1) if version_match else None
    if not version:
        errors.append("manifest.sii: package_version is missing")

    for field in ("display_name", "author", "icon", "description_file"):
        if not re.search(rf"{field}:\s*\"[^\"]+\"", text):
            errors.append(f"manifest.sii: {field} is missing")

    errors.extend(category_errors(text, "manifest.sii"))

    for referenced in (mod_spec.ICON_FILE, mod_spec.DESCRIPTION_FILE):
        if not os.path.isfile(os.path.join(base_dir, referenced)):
            errors.append(f"Missing referenced file: {referenced}")
        if referenced not in text:
            errors.append(f"manifest.sii: {referenced} is not referenced")

    icon_path = os.path.join(base_dir, mod_spec.ICON_FILE)
    if os.path.isfile(icon_path):
        with open(icon_path, "rb") as f:
            errors.extend(icon_errors(f.read(), mod_spec.ICON_FILE))

    if text.count("{") != text.count("}"):
        errors.append("manifest.sii: unbalanced braces")

    return errors, version


def check_engine_content(truck, hp, text):
    """Compare one engine file with the canonical template. Return errors."""
    normalized = text.replace("\r\n", "\n")
    expected = mod_spec.render_engine(truck, hp)
    if normalized == expected:
        return []
    for line in normalized.splitlines():
        if line.lstrip().startswith("@include") and not line.startswith("@"):
            return [f"{truck} eng_{hp}: @include must start at column 0"]
    if 'accessory_engine_data' not in normalized:
        return [f"{truck} eng_{hp}: missing accessory_engine_data"]
    if f"eng_{hp}.{truck}.engine" not in normalized:
        return [f"{truck} eng_{hp}: accessory name does not match truck folder"]
    if f"\ttorque: {mod_spec.torque_for(hp)}\n" not in normalized:
        return [f"{truck} eng_{hp}: wrong torque value"]
    if '\n@include "sound.sui"\n' not in normalized:
        return [f"{truck} eng_{hp}: missing sound.sui include at column 0"]
    return [f"{truck} eng_{hp}: content differs from the generator template"]


def check_stock_override_content(truck, file_name, text):
    """Check that a stock engine override only unlocks the engine. Return errors."""
    errors = []
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    label = f"{truck} {file_name}"
    if "accessory_engine_data" not in normalized:
        errors.append(f"{label}: missing accessory_engine_data")
    if f".{truck}.engine" not in normalized:
        errors.append(f"{label}: accessory name does not match truck folder")
    unlocks = re.findall(r"(?m)^\s*unlock:\s*(\d+)\s*$", normalized)
    if not unlocks:
        errors.append(f"{label}: missing unlock")
    elif any(value != "0" for value in unlocks):
        errors.append(f"{label}: unlock must be 0")
    if normalized.count("{") != normalized.count("}"):
        errors.append(f"{label}: unbalanced braces")
    return errors


def stock_override_rel_paths(base_dir, game):
    """Return the archive paths of every stock engine override in a source tree."""
    trucks = mod_spec.GAMES[game]["trucks"]
    source_dir = mod_spec.GAMES[game]["source_dir"]
    engine_names = {f"eng_{hp}.sii" for hp in mod_spec.horsepowers()}
    truck_root = os.path.join(base_dir, source_dir, "def", "vehicle", "truck")
    paths = set()
    for truck in trucks:
        engine_dir = os.path.join(truck_root, truck, "engine")
        if not os.path.isdir(engine_dir):
            continue
        for name in os.listdir(engine_dir):
            if name.endswith(".sii") and name not in engine_names:
                paths.add(f"def/vehicle/truck/{truck}/engine/{name}")
    return paths


def validate_source(base_dir, game):
    """Validate one game's source tree. Return (errors, stats)."""
    errors = []
    trucks = mod_spec.GAMES[game]["trucks"]
    source_dir = mod_spec.GAMES[game]["source_dir"]
    truck_root = os.path.join(base_dir, source_dir, "def", "vehicle", "truck")
    expected_hps = mod_spec.horsepowers()
    expected_names = {f"eng_{hp}.sii" for hp in expected_hps}
    engine_count = 0
    stock_count = 0

    if not os.path.isdir(truck_root):
        return [f"{game}: missing folder {source_dir}/def/vehicle/truck"], {
            "trucks": 0,
            "engines": 0,
            "stock_engines": 0,
        }

    on_disk = sorted(
        name
        for name in os.listdir(truck_root)
        if os.path.isdir(os.path.join(truck_root, name))
    )
    missing_trucks = sorted(set(trucks) - set(on_disk))
    extra_trucks = sorted(set(on_disk) - set(trucks))
    for truck in missing_trucks:
        errors.append(f"{game}: missing truck folder {truck}")
    for truck in extra_trucks:
        errors.append(f"{game}: unexpected truck folder {truck}")

    for truck in trucks:
        engine_dir = os.path.join(truck_root, truck, "engine")
        if not os.path.isdir(engine_dir):
            errors.append(f"{game}: {truck}: missing engine folder")
            continue

        files = set(os.listdir(engine_dir))
        for missing in sorted(expected_names - files):
            errors.append(f"{game}: {truck}: missing {missing}")
        for extra in sorted(files - expected_names):
            if not extra.endswith(".sii"):
                errors.append(f"{game}: {truck}: unexpected file {extra}")
                continue
            path = os.path.join(engine_dir, extra)
            with open(path, encoding="utf-8", newline="") as f:
                text = f.read()
            stock_count += 1
            for error in check_stock_override_content(truck, extra, text):
                errors.append(f"{game}: {error}")

        for hp in expected_hps:
            file_name = f"eng_{hp}.sii"
            if file_name not in files:
                continue
            path = os.path.join(engine_dir, file_name)
            with open(path, encoding="utf-8", newline="") as f:
                text = f.read()
            engine_count += 1
            for error in check_engine_content(truck, hp, text):
                errors.append(f"{game}: {error}")

    damage_path = os.path.join(base_dir, source_dir, *mod_spec.DAMAGE_REL_PATH.split("/"))
    if not os.path.isfile(damage_path):
        errors.append(f"{game}: missing {source_dir}/{mod_spec.DAMAGE_REL_PATH}")

    stats = {
        "trucks": len(trucks),
        "engines": engine_count,
        "stock_engines": stock_count,
    }
    return errors, stats


def validate_package(package_path, game, version, base_dir=BASE_DIR):
    """Validate one built .scs archive. Return (errors, stats)."""
    errors = []
    trucks = mod_spec.GAMES[game]["trucks"]
    expected_paths = {
        mod_spec.engine_rel_path(truck, hp)
        for truck in trucks
        for hp in mod_spec.horsepowers()
    }
    stock_expected = stock_override_rel_paths(base_dir, game)

    if not os.path.isfile(package_path):
        return [f"Missing package: {os.path.basename(package_path)}"], {
            "engines": 0,
            "stock_engines": 0,
        }

    try:
        with zipfile.ZipFile(package_path) as zipf:
            bad = zipf.testzip()
            if bad is not None:
                return [f"{os.path.basename(package_path)}: corrupt entry {bad}"], {
                    "engines": 0,
                    "stock_engines": 0,
                }
            names = set(zipf.namelist())

            for required in [mod_spec.MANIFEST_FILE, mod_spec.DESCRIPTION_FILE, mod_spec.ICON_FILE]:
                if required not in names:
                    errors.append(
                        f"{os.path.basename(package_path)}: missing {required}"
                    )

            required_dirs = {
                "def/",
                "def/vehicle/",
                "def/vehicle/truck/",
            }
            for truck in trucks:
                required_dirs.add(f"def/vehicle/truck/{truck}/")
                required_dirs.add(f"def/vehicle/truck/{truck}/engine/")
            for missing_dir in sorted(required_dirs - names):
                errors.append(
                    f"{os.path.basename(package_path)}: missing directory entry {missing_dir}"
                )

            if mod_spec.MANIFEST_FILE in names:
                manifest_text = zipf.read(mod_spec.MANIFEST_FILE).decode("utf-8")
                if f'package_version: "{version}"' not in manifest_text:
                    errors.append(
                        f"{os.path.basename(package_path)}: manifest version does not match {version}"
                    )
                for error in category_errors(
                    manifest_text, os.path.basename(package_path)
                ):
                    errors.append(error)

            if mod_spec.ICON_FILE in names:
                for error in icon_errors(
                    zipf.read(mod_spec.ICON_FILE), mod_spec.ICON_FILE
                ):
                    errors.append(f"{os.path.basename(package_path)}: {error}")

            engine_paths = {
                n for n in names if n.startswith("def/vehicle/truck/") and "/engine/eng_" in n
            }
            for missing in sorted(expected_paths - engine_paths)[:10]:
                errors.append(f"{os.path.basename(package_path)}: missing {missing}")
            for extra in sorted(engine_paths - expected_paths)[:10]:
                errors.append(f"{os.path.basename(package_path)}: unexpected {extra}")

            for rel_path in sorted(expected_paths & engine_paths):
                truck = rel_path.split("/")[3]
                hp = int(re.search(r"eng_(\d+)\.sii$", rel_path).group(1))
                text = zipf.read(rel_path).decode("utf-8")
                for error in check_engine_content(truck, hp, text):
                    errors.append(f"{os.path.basename(package_path)}: {error}")

            stock_paths = {
                n
                for n in names
                if n.startswith("def/vehicle/truck/")
                and "/engine/" in n
                and n.endswith(".sii")
            }
            for missing in sorted(stock_expected - stock_paths)[:10]:
                errors.append(f"{os.path.basename(package_path)}: missing {missing}")
            for extra in sorted(stock_paths - stock_expected - expected_paths)[:10]:
                errors.append(f"{os.path.basename(package_path)}: unexpected {extra}")
            for rel_path in sorted(stock_paths & stock_expected):
                truck = rel_path.split("/")[3]
                file_name = rel_path.rsplit("/", 1)[1]
                text = zipf.read(rel_path).decode("utf-8")
                for error in check_stock_override_content(truck, file_name, text):
                    errors.append(f"{os.path.basename(package_path)}: {error}")

            if mod_spec.DAMAGE_REL_PATH not in names:
                errors.append(
                    f"{os.path.basename(package_path)}: missing {mod_spec.DAMAGE_REL_PATH}"
                )
    except zipfile.BadZipFile:
        return [f"{os.path.basename(package_path)}: not a valid zip archive"], {
            "engines": 0,
            "stock_engines": 0,
        }

    return errors, {
        "engines": len(expected_paths),
        "stock_engines": len(stock_expected),
    }


def validate_money_package(package_path, game, version, base_dir=BASE_DIR):
    """Validate one built Money x44.8 .scs archive. Return (errors, stats)."""
    errors = []
    label = os.path.basename(package_path)
    if not os.path.isfile(package_path):
        return [f"Missing package: {label}"], {"files": 0}

    expected_names = {
        "manifest.sii",
        "description.txt",
        "mod_icon.jpg",
        "def/",
        mod_spec.MONEY_ECONOMY_REL_PATH,
        mod_spec.DAMAGE_REL_PATH,
    }
    try:
        with zipfile.ZipFile(package_path) as zipf:
            bad = zipf.testzip()
            if bad is not None:
                return [f"{label}: corrupt entry {bad}"], {"files": 0}
            names = set(zipf.namelist())

            for missing in sorted(expected_names - names):
                errors.append(f"{label}: missing {missing}")
            for extra in sorted(names - expected_names):
                errors.append(f"{label}: unexpected {extra}")
            if "def/" not in names:
                errors.append(f"{label}: missing directory entry def/")

            if "manifest.sii" in names:
                manifest_text = zipf.read("manifest.sii").decode("utf-8")
                if f'package_version: "{version}"' not in manifest_text:
                    errors.append(
                        f"{label}: manifest version does not match {version}"
                    )
                errors.extend(category_errors(manifest_text, label))
                for referenced in ("mod_icon.jpg", "description.txt"):
                    if referenced not in manifest_text:
                        errors.append(
                            f"{label}: manifest does not reference {referenced}"
                        )

            if "mod_icon.jpg" in names:
                for error in icon_errors(zipf.read("mod_icon.jpg"), "mod_icon.jpg"):
                    errors.append(f"{label}: {error}")

            if mod_spec.MONEY_ECONOMY_REL_PATH in names:
                text = zipf.read(mod_spec.MONEY_ECONOMY_REL_PATH).decode("utf-8")
                try:
                    template_text = money_generator.read_template(
                        game, base_dir=base_dir
                    )
                    for error in check_money_content(game, text, template_text):
                        errors.append(f"{label}: {error}")
                except (OSError, UnicodeDecodeError) as exc:
                    errors.append(f"{label}: cannot read template: {exc}")
    except zipfile.BadZipFile:
        return [f"{label}: not a valid zip archive"], {"files": 0}

    return errors, {
        "files": 1 if mod_spec.MONEY_ECONOMY_REL_PATH in names else 0
    }


def validate_all(base_dir=BASE_DIR, games=None, packages=False):
    """Validate sources and, optionally, the built packages. Return (errors, stats)."""
    games = games or list(mod_spec.GAMES)
    errors = []
    stats = {}

    manifest_errors, version = validate_manifest(base_dir)
    errors.extend(manifest_errors)

    for game in games:
        game_errors, game_stats = validate_source(base_dir, game)
        errors.extend(game_errors)
        stats[game] = game_stats

    money_stats = {}
    for game in mod_spec.MONEY_GAMES:
        if game not in games:
            continue
        src_errors, src_stats = validate_money_source(base_dir, game)
        errors.extend(src_errors)
        money_stats[game] = {"files": src_stats["files"]}
    stats["money"] = money_stats

    if version:
        errors.extend(validate_money_metadata(base_dir, version))
    else:
        errors.append("Cannot validate money manifest without a manifest version")

    if packages:
        if not version:
            errors.append("Cannot validate packages without a manifest version")
        else:
            for game in games:
                package_path = os.path.join(
                    base_dir, mod_spec.mod_filename(game, version)
                )
                pkg_errors, pkg_stats = validate_package(
                    package_path, game, version, base_dir
                )
                errors.extend(pkg_errors)
                stats[game]["package_engines"] = pkg_stats["engines"]
                stats[game]["package_stock_engines"] = pkg_stats["stock_engines"]
            for game in mod_spec.MONEY_GAMES:
                if game not in games:
                    continue
                money_path = os.path.join(
                    base_dir, mod_spec.money_mod_filename(game, version)
                )
                pkg_errors, pkg_stats = validate_money_package(
                    money_path, game, version, base_dir
                )
                errors.extend(pkg_errors)
                money_stats[game]["package_files"] = pkg_stats["files"]

    return errors, stats, version


def main():
    parser = argparse.ArgumentParser(
        description="Validate the Power Extreme Engines sources and packages."
    )
    parser.add_argument(
        "--root",
        default=BASE_DIR,
        help="Repository root folder (default: folder that contains scripts/).",
    )
    parser.add_argument(
        "--game",
        choices=["ets2", "ats", "all"],
        default="all",
        help="Game to validate (default: all).",
    )
    parser.add_argument(
        "--packages",
        action="store_true",
        help="Also validate the .scs packages in the repository root.",
    )
    args = parser.parse_args()

    games = ["ets2", "ats"] if args.game == "all" else [args.game]
    errors, stats, version = validate_all(
        base_dir=args.root, games=games, packages=args.packages
    )

    for game in games:
        game_stats = stats.get(game, {})
        print(
            f"[{mod_spec.GAMES[game]['short']}] version={version} "
            f"trucks={game_stats.get('trucks', 0)} engines={game_stats.get('engines', 0)}"
            f" stock_engines={game_stats.get('stock_engines', 0)}"
            + (
                f" package_engines={game_stats.get('package_engines', 0)}"
                f" package_stock_engines={game_stats.get('package_stock_engines', 0)}"
                if args.packages
                else ""
            )
        )

    for game in mod_spec.MONEY_GAMES:
        if game not in games:
            continue
        money_stats = stats.get("money", {}).get(game, {})
        print(
            f"[MONEY {mod_spec.MONEY_GAMES[game]['short']}] version={version} "
            f"multiplier=x{mod_spec.MONEY_MULTIPLIER} files={money_stats.get('files', 0)}"
            + (
                f" package_files={money_stats.get('package_files', 0)}"
                if args.packages
                else ""
            )
        )

    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for error in errors[:50]:
            print(f"  - {error}")
        if len(errors) > 50:
            print(f"  ... and {len(errors) - 50} more")
        return 1

    print("OK: all checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
