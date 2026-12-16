"""Validate the Antigravity Extreme Engines source trees and .scs packages."""

import argparse
import os
import re
import sys
import zipfile

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

import mod_spec  # noqa: E402

BASE_DIR = mod_spec.REPO_ROOT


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

    for referenced in (mod_spec.ICON_FILE, mod_spec.DESCRIPTION_FILE):
        if not os.path.isfile(os.path.join(base_dir, referenced)):
            errors.append(f"Missing referenced file: {referenced}")
        if referenced not in text:
            errors.append(f"manifest.sii: {referenced} is not referenced")

    if text.count("{") != text.count("}"):
        errors.append("manifest.sii: unbalanced braces")

    return errors, version


def check_engine_content(truck, hp, text):
    """Compare one engine file with the canonical template. Return errors."""
    normalized = text.replace("\r\n", "\n")
    expected = mod_spec.render_engine(truck, hp)
    if normalized == expected:
        return []
    if 'accessory_engine_data' not in normalized:
        return [f"{truck} eng_{hp}: missing accessory_engine_data"]
    if f"eng_{hp}.{truck}.engine" not in normalized:
        return [f"{truck} eng_{hp}: accessory name does not match truck folder"]
    if f"\ttorque: {mod_spec.torque_for(hp)}\n" not in normalized:
        return [f"{truck} eng_{hp}: wrong torque value"]
    if '@include "sound.sui"' not in normalized:
        return [f"{truck} eng_{hp}: missing sound.sui include"]
    return [f"{truck} eng_{hp}: content differs from the generator template"]


def validate_source(base_dir, game):
    """Validate one game's source tree. Return (errors, stats)."""
    errors = []
    trucks = mod_spec.GAMES[game]["trucks"]
    source_dir = mod_spec.GAMES[game]["source_dir"]
    truck_root = os.path.join(base_dir, source_dir, "def", "vehicle", "truck")
    expected_hps = mod_spec.horsepowers()
    expected_names = {f"eng_{hp}.sii" for hp in expected_hps}
    engine_count = 0

    if not os.path.isdir(truck_root):
        return [f"{game}: missing folder {source_dir}/def/vehicle/truck"], {
            "trucks": 0,
            "engines": 0,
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
            errors.append(f"{game}: {truck}: unexpected file {extra}")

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

    stats = {"trucks": len(trucks), "engines": engine_count}
    return errors, stats


def validate_package(package_path, game, version):
    """Validate one built .scs archive. Return (errors, stats)."""
    errors = []
    trucks = mod_spec.GAMES[game]["trucks"]
    expected_paths = {
        mod_spec.engine_rel_path(truck, hp)
        for truck in trucks
        for hp in mod_spec.horsepowers()
    }

    if not os.path.isfile(package_path):
        return [f"Missing package: {os.path.basename(package_path)}"], {"engines": 0}

    try:
        with zipfile.ZipFile(package_path) as zipf:
            bad = zipf.testzip()
            if bad is not None:
                return [f"{os.path.basename(package_path)}: corrupt entry {bad}"], {
                    "engines": 0
                }
            names = set(zipf.namelist())

            for required in [mod_spec.MANIFEST_FILE, mod_spec.DESCRIPTION_FILE, mod_spec.ICON_FILE]:
                if required not in names:
                    errors.append(
                        f"{os.path.basename(package_path)}: missing {required}"
                    )

            if mod_spec.MANIFEST_FILE in names:
                manifest_text = zipf.read(mod_spec.MANIFEST_FILE).decode("utf-8")
                if f'package_version: "{version}"' not in manifest_text:
                    errors.append(
                        f"{os.path.basename(package_path)}: manifest version does not match {version}"
                    )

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
    except zipfile.BadZipFile:
        return [f"{os.path.basename(package_path)}: not a valid zip archive"], {
            "engines": 0
        }

    return errors, {"engines": len(expected_paths)}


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

    if packages:
        if not version:
            errors.append("Cannot validate packages without a manifest version")
        else:
            for game in games:
                package_path = os.path.join(
                    base_dir, mod_spec.mod_filename(game, version)
                )
                pkg_errors, pkg_stats = validate_package(package_path, game, version)
                errors.extend(pkg_errors)
                stats[game]["package_engines"] = pkg_stats["engines"]

    return errors, stats, version


def main():
    parser = argparse.ArgumentParser(
        description="Validate the Antigravity Extreme Engines sources and packages."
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
            + (
                f" package_engines={game_stats.get('package_engines', 0)}"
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
