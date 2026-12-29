"""Makes scrapers/index.yml and the zip files that Stash installs from. Run it after every change of a scraper."""
import hashlib
import zipfile
from datetime import datetime, timezone
from pathlib import Path

folder = Path(__file__).parent / "scrapers"
now = datetime.now(timezone.utc)
entries = []
for file in sorted(f for f in folder.glob("*.yml") if f.name != "index.yml"):
    data = file.read_bytes()
    target = folder / f"{file.stem}.zip"
    # A fixed time in the zip, so the same scraper always gives the same file.
    info = zipfile.ZipInfo(file.name, (2026, 1, 1, 0, 0, 0))
    info.external_attr = 0o644 << 16
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(info, data, zipfile.ZIP_DEFLATED)
    entries.append(
        f"- id: {file.stem}\n"
        f"  name: {file.stem}\n"
        f"  version: {hashlib.sha256(data).hexdigest()[:8]}\n"
        f'  date: "{now:%Y-%m-%d %H:%M:%S}"\n'
        f"  path: {target.name}\n"
        f"  sha256: {hashlib.sha256(target.read_bytes()).hexdigest()}\n"
    )
(folder / "index.yml").write_text("".join(entries))
print(f"{len(entries)} scraper(s) in index.yml")
