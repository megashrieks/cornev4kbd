"""Pebble: low-profile keycaps for Corne B2. Run with Python and CadQuery."""

from pathlib import Path

import cadquery as cq


OUT = Path(__file__).resolve().parent
SLOT = 1.27  # Tune only this width for printer/material fit, not the whole cap.


def socket(slot):
    def cross(width, radius, z, height):
        plane = cq.Workplane("XY", origin=(0, 0, z))
        return (plane.rect(4.25, width).extrude(height)
                .union(plane.rect(width, 4.25).extrude(height))
                .edges("|Z").fillet(radius))

    # Flare only the sides of the arms, preserving material at their tips.
    grip = cross(slot, 0.15, 0.20, 2.90)
    mouth = cross(slot + 0.20, 0.25, 0, 0.20)
    guide = cq.Solid.makeLoft([part.faces("<Z").val().outerWire()
                               for part in (mouth, grip)], ruled=True)
    return grip.union(guide)


def keycap(width, homing=False, *, slot=SLOT):
    # The socket roof seats 0.5 mm below the underside of the touch surface.
    body = (cq.Workplane("XY", origin=(0, 0, 3.6))
            .box(width, 18, 2.4, centered=(True, True, False))
            .edges("|Z").fillet(2.35)
            .edges("<Z").fillet(0.42))
    dish = cq.Solid.makeCylinder(76, 40, (0, -20, 81.05), (0, 1, 0))
    if width > 18:
        dish = dish.rotate((0, 0, 0), (0, 0, 1), 90)
    body = body.cut(dish).faces(">Z").edges().fillet(0.67)
    # Keep the insertion diameter fixed; reinforce the joint above the switch rim.
    boss = cq.Workplane("XY").circle(2.65).extrude(3.6).edges("<Z").chamfer(0.04)
    root = cq.selectors.BoxSelector((-3, -3, 3.59), (3, 3, 3.61))
    body = body.union(boss).edges(root).fillet(0.30)
    body = body.cut(socket(slot))
    if homing:
        bar = (cq.Workplane("XY", origin=(0, -5.45, 4.75))
               .slot2D(5, 0.95).extrude(0.70).edges(">Z").fillet(0.35))
        body = body.union(bar)
    assert body.val().isValid() and body.solids().size() == 1
    return body


if __name__ == "__main__":
    for name, width, homing in (("1u", 18, False), ("1u-homing", 18, True),
                                ("1.5u-thumb", 27, False)):
        cap = keycap(width, homing)
        cq.exporters.export(cap, str(OUT / f"{name}.step"))
        cap.val().exportStl(str(OUT / f"{name}.stl"), tolerance=0.001,
                            angularTolerance=0.06, relative=False)
