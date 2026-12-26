"""Reproduce the one-dot 1u fit sample."""

import cadquery as cq

from pebble import OUT, SLOT, keycap


if __name__ == "__main__":
    folder = OUT / "calibration"
    folder.mkdir(exist_ok=True)
    dot = cq.Workplane("XY", origin=(0, -5.5, 3.6)).circle(0.6).extrude(0.35)
    cap = keycap(18).cut(dot)
    assert cap.val().isValid() and cap.solids().size() == 1
    cq.exporters.export(cap, str(folder / f"A-{SLOT:.3f}mm-qty2.step"))
