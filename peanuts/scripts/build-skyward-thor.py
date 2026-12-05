"""Build the Skyward Sword HD player for AYN Thor. Use --prepare-only to stage the companion."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import tempfile
import urllib.request

APP = Path(__file__).resolve().parents[2] / "android" / "app"
TITLE = "01002DA013484000"
FILE = f"{TITLE}-SkywardSwordHD-1.0.1.dsmod.zip"
URL = f"https://github.com/igawa6/eden-duo-companions/releases/download/skyward-sword-hd-1.0.1/{FILE}"
SHA = "256c441f220c61dcfca20729d63cfa56ad79f49d99c8785b9d1eef896de9f2d3"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--companion", type=Path, help="Use an existing copy of the official companion")
    parser.add_argument("--prepare-only", action="store_true")
    args = parser.parse_args()
    target = APP / "build" / "skywardAssets" / FILE
    if args.companion:
        data = args.companion.read_bytes()
    elif target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() == SHA:
        data = target.read_bytes()
    else:
        with urllib.request.urlopen(URL, timeout=60) as response:
            data = response.read(2 << 20)
    if hashlib.sha256(data).hexdigest() != SHA:
        parser.exit(1, "Companion checksum mismatch. Use the official 1.0.1 release.\n")
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as temp:
        temp.write(data)
    Path(temp.name).replace(target)
    print(f"Verified {FILE}", flush=True)
    if not args.prepare_only:
        subprocess.run(["sh", "gradlew", "apk", "-PnxApp=peanuts", "-PnxAppId=skywardthor",
                        "-PnxLabel=Skyward Thor", f"-PnxGames={TITLE}", "-PnxPackEngine=native",
                        "-PnxKits=bundled", "-PnxMinSdk=33"], cwd=APP, check=True)


if __name__ == "__main__":
    main()
