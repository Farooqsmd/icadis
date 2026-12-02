import glob
import os
import re
import zipfile

BASE_DIR = r"F:\ICADIS 2028\website"
OUT_ZIP = r"F:\ICADIS 2028\icadis2028-godaddy-upload.zip"


def collect_referenced_assets(html_paths):
    refs = set()
    for hp in html_paths:
        with open(hp, "r", encoding="utf-8") as f:
            content = f.read()
        for match in re.findall(r"assets/[A-Za-z0-9_.\-/ ]+", content):
            refs.add(match.replace("/", os.sep))
    return sorted(refs)


def build_zip():
    html_files = sorted(glob.glob(os.path.join(BASE_DIR, "*.html")))
    static_files = [
        "contact_process.php",
        ".htaccess",
        os.path.join("css", "style.css"),
        os.path.join("js", "main.js"),
    ]
    asset_files = collect_referenced_assets(html_files)

    all_rel_files = [os.path.basename(h) for h in html_files] + static_files + asset_files

    with zipfile.ZipFile(OUT_ZIP, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel in all_rel_files:
            abs_path = os.path.join(BASE_DIR, rel)
            if not os.path.exists(abs_path):
                raise FileNotFoundError(f"Missing required deploy file: {abs_path}")
            zf.write(abs_path, arcname=rel.replace(os.sep, "/"))

    size_mb = os.path.getsize(OUT_ZIP) / (1024 * 1024)
    print(f"Created clean GoDaddy deployment ZIP: {OUT_ZIP} ({size_mb:.2f} MB, {len(all_rel_files)} files)")


if __name__ == "__main__":
    build_zip()
