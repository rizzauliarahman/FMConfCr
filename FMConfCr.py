import os
from xml_processor import backup_xml, write_xml
from picture_scanner import scan_images


def main_process():
    # ---------------- CONFIG ----------------
    faces_folder = os.path.dirname(os.path.abspath(__file__))  # folder where script runs
    config_file = os.path.join(faces_folder, "config.xml")
    backup_file = os.path.join(faces_folder, "backupconfig.xml")
    skipped_file = os.path.join(faces_folder, "skipped_log.txt")

    header = "<record>\n\t<boolean id=\"preload\" value=\"false\"/>\n\t<boolean id=\"amap\" value=\"false\"/>\n\t<list id=\"maps\">"
    footer = "\t</list>\n</record>"

    backup_xml(config_file, backup_file)
    records, skipped = scan_images(faces_folder, skipped_file)
    write_xml(config_file, records, skipped, header, footer)

    input("\nPress Enter to exit...")  # keep terminal open
