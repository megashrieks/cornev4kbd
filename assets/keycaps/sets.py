"""Build dot-free B2 sets. Requires CadQuery 2.8 and Arial Bold."""

from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

import cadquery as cq

from calibration import BATCH
from pebble import OUT, keycap


ROWS = [
    "TAB Q W E R T Y U I O P BSPC",
    "CTRL A S D F G H J K L SEMI QUOTE",
    "SHIFT Z X C V B N M COMMA DOT SLASH ESC",
    "GUI LOWER SPACE ENTER RAISE ALT",
]
PUNCT = {"SEMI": ";:", "QUOTE": "'\"", "COMMA": ",<", "DOT": ".>", "SLASH": "/?"}
BLANKS = ("1u-qty38", "1u-homing-qty2", "1.5u-thumb-qty2")


def engraved(blank, name):
    # Punctuation pairs are stored base first, but printed with Shift above.
    for lower, char in enumerate(reversed(PUNCT.get(name, name))):
        size = 5.5 if char in ".,'\"" else 3.1
        shape = cq.Workplane("XY").text(char, size, 2, font="Arial", kind="bold",
                                        combine=False).val()
        box = shape.BoundingBox()
        if not lower:
            center_x = -6.6 + box.xlen / 2
        y = -1.5 - box.center.y if lower else 6.6 - box.ymax
        stamp = shape.translate((center_x - box.center.x, y, 4.90))
        result = blank.cut(stamp)
        assert result.val().Volume() < blank.val().Volume() - 0.1, name
        blank = result
    return blank


def export(parts, dest):
    with TemporaryDirectory() as scratch, ZipFile(dest, "w", ZIP_DEFLATED) as archive:
        for name, cap in parts:
            assert cap.solids().size() == 1 and cap.val().isValid(), name
            path = Path(scratch) / f"{name}.step"
            cq.exporters.export(cap, str(path))
            archive.write(path, path.name)


def legends(blanks):
    for row in ROWS:
        for name in row.split():
            thumb = name in ("SPACE", "ENTER")
            kind = 2 if thumb else 1 if name in ("F", "J") else 0
            cap = blanks[kind]
            if len(name) == 1 or name in PUNCT:
                cap = engraved(cap, name)
            yield f"{BLANKS[kind].split('-qty')[0]}-{name}", cap


if __name__ == "__main__":
    folder = OUT / "sets"
    folder.mkdir(exist_ok=True)
    for dots, (label, slot, _) in enumerate(BATCH, 1):
        prefix = f"{label}-{dots}dot-{slot:.3f}mm"
        size = folder / prefix
        size.mkdir(exist_ok=True)
        blanks = [keycap(18, slot=slot), keycap(18, True, slot=slot), keycap(27, slot=slot)]
        export(zip(BLANKS, blanks), size / f"{prefix}-blank.zip")
        export(legends(blanks), size / f"{prefix}-qwerty.zip")
        print(prefix, flush=True)
