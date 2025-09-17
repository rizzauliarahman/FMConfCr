import os
import shutil


def write_xml(config_filename: str, records: list, skipped: list, header: str, footer: str):
    with open(config_filename, "w", encoding="utf-8") as f:
        f.write(header + "\n")
        f.write("\n".join(records) + "\n")
        f.write(footer)

    print(f"\n✅ Config.xml generated with {len(records)} records at '{config_filename}'")

    if skipped:
        print(f"⚠ Skipped {len(skipped)} files (full list saved to {config_filename}):")
        for s in skipped:
            print("   -", s)


def backup_xml(config_filename: str, backup_filename: str):
    if os.path.exists(config_filename) and os.path.getsize(config_filename) > 0:
        shutil.copy2(config_filename, backup_filename)
        print(f"Backup created: {backup_filename}")
    else:
        print("No existing config.xml to backup.")
