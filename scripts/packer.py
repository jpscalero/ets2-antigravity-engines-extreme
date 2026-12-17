import argparse
import logging
import os
import sys
import zipfile

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger("Power_Extreme_Engines_Packer")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

import mod_spec  # noqa: E402

BASE_DIR = mod_spec.REPO_ROOT

# Shared metadata files stored in the archive root
ROOT_FILES = [mod_spec.MANIFEST_FILE, mod_spec.DESCRIPTION_FILE, mod_spec.ICON_FILE]
MONEY_ROOT_FILES = list(mod_spec.MONEY_ROOT_FILES)


def write_directory_entries(zipf, source_path):
    """Add explicit directory entries so the game lists new files in mods."""
    dirs = set()
    for root, subdirs, _files in os.walk(source_path):
        for name in subdirs:
            rel = os.path.relpath(os.path.join(root, name), source_path)
            dirs.add(rel.replace(os.sep, "/"))
    for rel in sorted(dirs):
        info = zipfile.ZipInfo(rel + "/")
        info.compress_type = zipfile.ZIP_STORED
        info.external_attr = (0o40775 << 16) | 0x10
        zipf.writestr(info, b"")


def pack_mod(source_dir, mod_name, base_dir=BASE_DIR, output_dir=None):
    """Pack one source folder into a game-ready .scs archive."""
    output_dir = output_dir or base_dir
    source_path = os.path.join(base_dir, source_dir)
    if not os.path.isdir(source_path):
        logger.error(f"Directory {source_dir} not found!")
        return None

    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, mod_name)
    logger.info(f"Packing {source_dir} into {mod_name}...")

    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        write_directory_entries(zipf, source_path)
        for root, _dirs, files in os.walk(source_path):
            for file in files:
                file_path = os.path.join(root, file)
                # Archive path must be relative to the source folder
                archive_path = os.path.relpath(file_path, source_path)
                zipf.write(file_path, archive_path.replace(os.sep, "/"))

        for f in ROOT_FILES:
            root_file = os.path.join(base_dir, f)
            if os.path.exists(root_file):
                zipf.write(root_file, f)

    logger.info(f"Packed {output_path}")
    return output_path


def pack_money_mod(source_dir, mod_name, base_dir=BASE_DIR, output_dir=None):
    """Pack one Money x44.8 source folder with its metadata into a .scs archive."""
    output_dir = output_dir or base_dir
    source_path = os.path.join(base_dir, source_dir)
    meta_path = os.path.join(base_dir, mod_spec.MONEY_META_DIR)
    if not os.path.isdir(source_path):
        logger.error(f"Directory {source_dir} not found!")
        return None

    for file_name in MONEY_ROOT_FILES:
        if not os.path.isfile(os.path.join(meta_path, file_name)):
            logger.error(f"Missing {mod_spec.MONEY_META_DIR}/{file_name}!")
            return None

    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, mod_name)
    logger.info(f"Packing {source_dir} into {mod_name}...")

    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        write_directory_entries(zipf, source_path)
        for root, _dirs, files in os.walk(source_path):
            for file in files:
                file_path = os.path.join(root, file)
                archive_path = os.path.relpath(file_path, source_path)
                zipf.write(file_path, archive_path.replace(os.sep, "/"))

        for file_name in MONEY_ROOT_FILES:
            zipf.write(os.path.join(meta_path, file_name), file_name)

    logger.info(f"Packed {output_path}")
    return output_path


def pack_money_all(base_dir=BASE_DIR, output_dir=None):
    """Pack both Money x44.8 packages. Return a list of output paths."""
    version = mod_spec.read_version(base_dir)
    outputs = []
    for game, game_data in mod_spec.MONEY_GAMES.items():
        source_dir = game_data["source_dir"]
        mod_name = mod_spec.money_mod_filename(game, version)
        output = pack_money_mod(
            source_dir, mod_name, base_dir=base_dir, output_dir=output_dir
        )
        if output is None:
            raise RuntimeError(f"Could not pack money mod for {game} ({source_dir})")
        outputs.append(output)
    return outputs


def pack_all(base_dir=BASE_DIR, output_dir=None):
    """Pack both the ETS2 and ATS packages. Return a list of output paths."""
    version = mod_spec.read_version(base_dir)
    outputs = []
    for game in mod_spec.GAMES:
        source_dir = mod_spec.GAMES[game]["source_dir"]
        mod_name = mod_spec.mod_filename(game, version)
        output = pack_mod(source_dir, mod_name, base_dir=base_dir, output_dir=output_dir)
        if output is None:
            raise RuntimeError(f"Could not pack {game} ({source_dir})")
        outputs.append(output)
    return outputs


def main():
    parser = argparse.ArgumentParser(
        description="Build the ETS2 and ATS .scs packages (engine and Money x44.8 mods)."
    )
    parser.add_argument(
        "--output-dir",
        default=BASE_DIR,
        help="Folder for the generated .scs files (default: repository root).",
    )
    parser.add_argument(
        "--mod",
        choices=["engines", "money", "all"],
        default="all",
        help="Which mod packages to build (default: all).",
    )
    args = parser.parse_args()

    try:
        outputs = []
        if args.mod in ("engines", "all"):
            outputs.extend(pack_all(output_dir=args.output_dir))
        if args.mod in ("money", "all"):
            outputs.extend(pack_money_all(output_dir=args.output_dir))
    except (RuntimeError, ValueError, OSError) as exc:
        logger.error(str(exc))
        return 1

    logger.info(f"Built {len(outputs)} packages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
