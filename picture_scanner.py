import os


valid_exts = {".png", ".jpg", ".jpeg"}


def scan_images(imgs_folder: str, skipped_filename: str):
    """
    :param imgs_folder: location to scan for player face images
    :param skipped_filename: filename to save the info of the skipped images
    :return:
    """
    records = []
    skipped = []

    all_files = list(os.scandir(imgs_folder))
    total_files = len(all_files)
    print(f"\nScanning {total_files} files for valid face images...\n")

    with open(skipped_filename, "w", encoding="utf-8") as log:
        for i, entry in enumerate(all_files, 1):
            if entry.is_file():
                name, ext = os.path.splitext(entry.name)
                ext = ext.lower()
                if ext in valid_exts and name.isdigit():
                    records.append(f'\t\t<record from="{name}" to="graphics/pictures/person/{name}/portrait"/>')
                elif ext in valid_exts:
                    skipped.append(f"{entry.name} → bad filename")
                    log.write(f"{entry.name} → bad filename\n")
                else:
                    skipped.append(f"{entry.name} → unsupported extension")
                    log.write(f"{entry.name} → unsupported extension\n")

            # show progress every 50k files or at the end
            if i % 50000 == 0 or i == total_files:
                print(f"   → Processed {i}/{total_files} files")

    # sort records by numeric ID
    records.sort(key=lambda r: int(r.split('"')[1]))
    return records, skipped




