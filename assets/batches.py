"""Build loose-part MJF batches from the individual production models."""

from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

import cadquery as cq
import trimesh


ROOT = Path(__file__).resolve().parent
SUPPORTS = ROOT / "supports"
FIT = "A-1dot-1.225mm"
SETS = ROOT / "keycaps" / "sets" / FIT


def grid(parts, columns, pitch):
    placed = []
    for i, part in enumerate(parts):
        row, col = divmod(i, columns)
        if col == 0:
            x = 0
        offset = (x, row * pitch, 0) - part.bounds[0]
        placed.append(part.copy().apply_translation(offset))
        x += part.extents[0] + 4
    return placed


def batch(path, placed):
    mesh = trimesh.util.concatenate(placed)
    mesh.export(path)
    print(path.name, mesh.extents.round(3))


def collars():
    rows = []
    for height in (6, 8):
        part = trimesh.load_mesh(SUPPORTS / f"collar-for-{height}mm.stl")
        batch(SUPPORTS / f"collars-for-{height}mm-12pcs.stl", grid([part] * 12, 4, 10))
        rows.extend([part] * 12)
    with ZipFile(ROOT / "B2-printable-8mm.zip", "w", ZIP_DEFLATED) as pack:
        for plate in ("top", "bottom"):
            pack.write(ROOT / "plates" / f"{plate}.stl", f"{plate}-print-2.stl")
        pack.write(SUPPORTS / "collars-for-8mm-12pcs.stl", "collars-for-8mm-12pcs-print-1.stl")
    return grid(rows, 12, 10)


def caps(style):
    with TemporaryDirectory() as tmp, ZipFile(SETS / f"{FIT}-{style}.zip") as archive:
        for name in archive.namelist():
            solid = cq.importers.importStep(archive.extract(name, tmp)).val()
            path = Path(tmp) / "cap.stl"
            solid.exportStl(str(path), tolerance=0.008, angularTolerance=0.16, relative=False)
            mesh = trimesh.load_mesh(path)
            assert mesh.is_volume and abs(mesh.volume / solid.Volume() - 1) < 0.002, name
            yield mesh


def keycaps():
    main = list(caps("qwerty"))
    standard, homing, thumb = caps("blank")
    assert len(main) == 42
    spares = [standard, standard, standard, homing, thumb]
    # Leave the wider thumbs in the last, shorter row.
    return grid(sorted(main + spares, key=lambda p: p.extents[0] > 20), 7, 22)


def with_plates(base):
    # Powder supports separate layers in MJF. Keep the original XY footprint.
    parts = [base]
    for plate in ("top", "bottom"):
        model = trimesh.load_mesh(ROOT / "plates" / f"{plate}.stl", process=False)
        offset = base.bounds.mean(axis=0) - model.bounds.mean(axis=0)
        for _ in range(2):
            offset[2] = parts[-1].bounds[1, 2] + 4 - model.bounds[0, 2]
            parts.append(model.copy().apply_translation(offset))
    batch(ROOT / "B2-MJF-47caps-24collars-4plates.stl", parts)


if __name__ == "__main__":
    parts = keycaps()
    y = max(p.bounds[1, 1] for p in parts) + 4
    parts.extend(p.apply_translation((0, y, 0)) for p in collars())
    base = ROOT / "B2-MJF-47caps-24collars.stl"
    batch(base, parts)
    with_plates(trimesh.load_mesh(base, process=False))
