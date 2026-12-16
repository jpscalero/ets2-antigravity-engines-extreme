import os
import zipfile
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger("Antigravity_Packer")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (source folder, output .scs file)
MODS = [
    ("mod_files", "Antigravity_Extreme_Engines_ETS2_v1.1.scs"),
    ("mod_files_ats", "Antigravity_Extreme_Engines_ATS_v1.1.scs"),
]

# Shared metadata files stored in the archive root
ROOT_FILES = ["manifest.sii", "description.txt", "mod_icon.png"]


def pack_mod(source_dir, mod_name):
    source_path = os.path.join(BASE_DIR, source_dir)
    if not os.path.isdir(source_path):
        logger.error(f"Directory {source_dir} not found!")
        return False

    output_path = os.path.join(BASE_DIR, mod_name)
    logger.info(f"Packing {source_dir} into {mod_name}...")

    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(source_path):
            for file in files:
                file_path = os.path.join(root, file)
                # Archive path must be relative to the source folder
                archive_path = os.path.relpath(file_path, source_path)
                zipf.write(file_path, archive_path.replace(os.sep, "/"))

        for f in ROOT_FILES:
            root_file = os.path.join(BASE_DIR, f)
            if os.path.exists(root_file):
                zipf.write(root_file, f)

    logger.info(f"Packed {output_path}")
    return True


def pack_all():
    ok = True
    for source_dir, mod_name in MODS:
        if not pack_mod(source_dir, mod_name):
            ok = False
    return ok


if __name__ == "__main__":
    raise SystemExit(0 if pack_all() else 1)
