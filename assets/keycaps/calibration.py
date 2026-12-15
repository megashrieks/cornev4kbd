"""Generate one STEP per 1u test variant. Order the quantity in each filename."""

from zipfile import ZipFile, ZIP_DEFLATED

import cadquery as cq

from pebble import OUT, keycap


BATCH = [("A", 1.225, 2), ("B", 1.250, 3), ("C", 1.270, 5),
         ("D", 1.300, 4), ("E", 1.325, 3)]


if __name__ == "__main__":
    folder = OUT / "calibration"
    folder.mkdir(exist_ok=True)
    with ZipFile(OUT.parent / "pebble-17-step.zip", "w", ZIP_DEFLATED) as archive:
        for count, (label, slot, qty) in enumerate(BATCH, 1):
            points = [(2 * i - (count - 1), -5.5) for i in range(count)]
            dots = (cq.Workplane("XY", origin=(0, 0, 3.6))
                    .pushPoints(points).circle(0.6).extrude(0.35))
            cap = keycap(18, slot=slot).cut(dots)
            assert cap.val().isValid() and cap.solids().size() == 1
            path = folder / f"{label}-{slot:.3f}mm-qty{qty}.step"
            cq.exporters.export(cap, str(path))
            archive.write(path, path.name)
