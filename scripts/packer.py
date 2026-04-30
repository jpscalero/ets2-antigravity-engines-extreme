import os
import zipfile
import logging

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger("Antigravity_Packer")

MOD_NAME = "Antigravity_Extreme_Engines_v1.0.scs"
MOD_FILES_DIR = "mod_files"

def pack_mod():
    if not os.path.exists(MOD_FILES_DIR):
        logger.error(f"Directory {MOD_FILES_DIR} not found!")
        return

    logger.info(f"Packing mod into {MOD_NAME}...")
    
    with zipfile.ZipFile(MOD_NAME, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(MOD_FILES_DIR):
            for file in files:
                file_path = os.path.join(root, file)
                # Archive path should be relative to MOD_FILES_DIR
                archive_path = os.path.relpath(file_path, MOD_FILES_DIR)
                zipf.write(file_path, archive_path)
    
    # Also include manifest and description from root if they exist
    root_files = ["manifest.sii", "description.txt", "mod_icon.png"]
    with zipfile.ZipFile(MOD_NAME, 'a', zipfile.ZIP_DEFLATED) as zipf:
        for f in root_files:
            if os.path.exists(f):
                zipf.write(f, f)

    logger.info("Packing complete.")

if __name__ == "__main__":
    pack_mod()
