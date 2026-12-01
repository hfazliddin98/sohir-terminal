#!/usr/bin/env python3
"""
Bootstrap zip fayllaridagi barcha binariy/text fayllarda
`com.termux` -> `com.sohirz` almashtirish (bir xil uzunlik, offset buzilmaydi).
"""
import os, sys, zipfile, shutil

OLD = b"com.termux"
NEW = b"com.sohirz"


def patch_zip(zip_path):
    tmp_zip = zip_path + ".tmp"
    patched_count = 0
    with zipfile.ZipFile(zip_path, 'r') as zin:
        with zipfile.ZipFile(tmp_zip, 'w', zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = zin.read(item.filename)
                new_data = data.replace(OLD, NEW)
                if data != new_data:
                    patched_count += 1
                zout.writestr(item, new_data)
    shutil.move(tmp_zip, zip_path)
    print(f"Patched {zip_path}: {patched_count} files modified")


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        patch_zip(arg)
