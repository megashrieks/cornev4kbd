"""Check centered rectangular skirts. Requires sexpdata and shapely >= 2."""

import argparse
from itertools import combinations
from pathlib import Path

import sexpdata
from shapely import Point, box
from shapely.affinity import rotate, scale, translate


def children(obj, name):
    return [v for v in obj if isinstance(v, list) and str(v[0]) == name]


def field(obj, name):
    return children(obj, name)[0][1:]


def skirts(board, width, depth, thumb, right=False):
    caps = {}
    for part in children(board, "footprint"):
        if not part[1].startswith("Corne:ChocV2_AB_"):
            continue
        ref = field(part, "property")[1]
        x, y, angle = (field(part, "at") + [0])[:3]
        w = thumb if part[1].endswith("_1_5u") else width
        rect = box(-w / 2, -depth / 2, w / 2, depth / 2)
        cap = translate(rotate(rect, -angle, origin=(0, 0)), x, y)
        caps[ref] = scale(cap, -1, 1, origin=(0, 0)) if right else cap
    if len(caps) != 21 or "SW21" not in caps:
        raise ValueError("Expected 21 keys including the 1.5u thumb")
    return caps


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("width", type=float, help="1u skirt width (mm)")
    cli.add_argument("depth", type=float, help="Common skirt depth (mm)")
    cli.add_argument("thumb", type=float, help="1.5u long dimension (mm)")
    cli.add_argument("--margin", type=float, default=0.0, help="Minimum extra gap (mm)")
    cli.add_argument("--head", type=float, default=4.0, help="Measured screw head diameter (mm)")
    args = cli.parse_args()
    if min(args.width, args.depth, args.thumb, args.head) <= 0 or args.margin < 0:
        cli.error("Dimensions must be positive and margin nonnegative")
    root = Path(__file__).resolve().parent
    board = sexpdata.loads(next(root.glob("*.kicad_pcb")).read_text(encoding="utf8"))
    failed = False
    for right in (False, True):
        caps = skirts(board, args.width, args.depth, args.thumb, right)
        gaps = [(caps[a].distance(caps[b]), a, b) for a, b in combinations(caps, 2)]
        gap, a, b = min(gaps)
        thumb_gap, neighbor = min((c.distance(caps["SW21"]), k)
                                  for k, c in caps.items() if k != "SW21")
        print(f"{'Right' if right else 'Left'}: {len(gaps)} pairs; minimum {a}/{b} "
              f"{gap:.3f} mm; thumb SW21/{neighbor} {thumb_gap:.3f} mm")
        bad = [(a, b) for d, a, b in gaps if d < 1e-6 or d + 1e-6 < args.margin]
        if bad:
            failed = True
            print("Touching, overlapping or below margin:", bad)
        sign = -1 if right else 1
        mounts = [Point(sign * x, y) for x, y in
                  (field(h, "center") for h in children(board, "gr_circle"))]
        center = 187.05 + (1.27 if right else -1.27)
        controller = box(center - 9.15, 107, center + 9.15, 144)
        if right:
            controller = scale(controller, -1, 1, origin=(0, 0))
        clearance = min(c.distance(controller) for c in caps.values())
        print(f"Minimum gap to 18.3 mm controller: {clearance:.3f} mm")
        failed |= clearance < 1e-6 or clearance + 1e-6 < args.margin
        under = sum(any(p.distance(c) < args.head / 2 for c in caps.values()) for p in mounts)
        print(f"{under}/{len(mounts)} screw heads ({args.head:g} mm OD) project under skirts; "
              "check vertical clearance at bottom-out.")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
