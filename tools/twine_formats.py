"""Vytáhne story formats z aplikace Twine pro Tweego.

Twine 2 má formáty příběhů (Harlowe, SugarCube, Chapbook, …) zabalené
v archivu Electronu `app.asar`. Tweego je hledá mimo jiné v `~/.storyformats`,
takže po jejich vytažení tam používají obě aplikace stejné verze. Po aktualizaci
Twine skript spusťte znovu; nové verze přibudou vedle starých.

Použití:
    python3 -I tools/twine_formats.py            # vytáhne do ~/.storyformats
    python3 -I tools/twine_formats.py --list     # jen vypíše, co v Twine je
    python3 -I tools/twine_formats.py <app.asar> <cíl>

Ověření: `tweego --list-formats`.

Formát asar: Chromium Pickle s velikostí hlavičky (uint32 na offsetu 4)
a délkou JSONu (uint32 na offsetu 12), JSON se stromem souborů od offsetu 16,
data souborů začínají na 8 + velikost hlavičky a `offset` v JSONu je relativní
k tomuto začátku. Ověřeno 2026-11-29 na Twine 2.12.1 z Homebrew (cask `twine-app`).
"""
import json
import struct
import sys
from pathlib import Path

DEFAULT_ASAR = Path("/Applications/Twine.app/Contents/Resources/app.asar")
DEFAULT_DEST = Path.home() / ".storyformats"


def walk(node, prefix=""):
    for name, child in node.get("files", {}).items():
        path = f"{prefix}/{name}" if prefix else name
        if "files" in child:
            yield from walk(child, path)
        else:
            yield path, child


def main():
    args = sys.argv[1:]
    list_only = "--list" in args
    args = [a for a in args if a != "--list"]
    asar = Path(args[0]) if args else DEFAULT_ASAR
    dest = Path(args[1]) if len(args) > 1 else DEFAULT_DEST

    data = asar.read_bytes()
    header_size = struct.unpack_from("<I", data, 4)[0]
    json_len = struct.unpack_from("<I", data, 12)[0]
    header = json.loads(data[16:16 + json_len])
    base = 8 + header_size
    files = dict(walk(header))
    format_dirs = sorted({p.rsplit("/", 1)[0] for p in files if p.endswith("/format.js")})
    if not format_dirs:
        sys.exit(f"v {asar} není žádný format.js")

    for d in format_dirs:
        print(d.rsplit("/", 1)[1])
    if list_only:
        return

    count = 0
    for d in format_dirs:
        name = d.rsplit("/", 1)[1]
        for p, meta in files.items():
            if not p.startswith(d + "/"):
                continue
            if meta.get("unpacked"):
                sys.exit(f"soubor {p} je mimo asar (unpacked), nevytahuji")
            off = base + int(meta["offset"])
            out = dest / name / p[len(d) + 1:]
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(data[off:off + meta["size"]])
            count += 1
    print(f"{len(format_dirs)} formátů, {count} souborů -> {dest}")


main()
