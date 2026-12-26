# Corne Wireless B2: engineering handoff

Start with [the build guide](README.md), [fabrication notes](assets/ASSEMBLY.txt)
and [the keycap ordering guide](assets/keycaps/sets/README.md). Check the current
branch, working tree and recent commits before editing. Preserve local changes.
These are the project decisions as of 2026-12-25, not a record of full physical
acceptance. Update this file if hardware, validated results or workflows change.

## What is current

- One 42-key wireless Corne-inspired prototype, not the official v4.1 PCB or
  a drop-in fit for its cases. Keep the one `corne-wireless-reversible-revB`
  project. Its directory name is historical; the fabrication revision is B2-8mm.
  Do not restore the superseded boards or substitute older Gerbers.
- One reversible 21-key PCB, one flat top profile and one bottom profile.
  Make two identical copies of each, **never mirror the fabrication files**.
  Flip one physical set for the right hand. Top plate follows the thumb edge
  and leaves the nice!nano exposed. No hood, magnets, travel case, TRRS,
  display or per-key lighting in this design.
- Black solder mask, white silkscreen, black Pebble caps. Specify mask colour
  to the fab; it is not selected by a Gerber filename. Copper-free FR4 or
  nonconductive printed plates are the baseline. The materials gallery shows
  concepts, not approval to use metal. Recheck antenna performance, insulation,
  cell clearance and switch retention before any conductive plate change.

## Electrical and mechanical constraints

- The KiCad schematic, board, project, local libraries and `plates/` profiles
  in the project directory are the editable PCB sources. Keep board footprints
  and the local libraries consistent. Keep the existing attribution and licenses.
- Choc V2 Red `CPG135301D01` takes an MX-cross **keycap**, not an MX socket.
  Target Kailh Choc `CPG135001S30` hot-swap sockets. Check the actual vendor
  part and test one switch/socket before bulk assembly. The drawings show
  2.10 vs 2.20 mm nominal vertical contact spacing; intended compatibility is
  not a measured fit. The guide slots accommodate differing D01 drawings.
- Keys, controller and reset on front A (left) or back B (right). Sockets and
  SOD-123 diodes on the opposite face. Follow that face's cathode mark.
  With USB away and keys up, use only boxed header columns 1 and 3 from the
  left. Wrong headers risk a supply short. Check continuity before power.
- Two-layer 1.6 mm FR4, 1 oz, 0.2 mm tracks/clearance, 0.30 mm minimum drill.
  In `assets/gerbers/B2-pcb-1.6mm.zip` expect both copper, mask and silk
  layers, Edge.Cuts, PTH and NPTH. Per board: **five 5.1 mm routed standoff
  passages in Edge.Cuts**, not the 21 **5.0 mm switch centre drills**.
  Check all 42 unplated 1.6 x 2.0 mm slots survive CAM. Top/bottom Gerber
  packages are separate mechanical profiles, not additional PCB layers.
- Five M2 x 8 mm female/female posts per half pass through the PCB. Use
  M2 x 3 mm screws from both ends, 20 total; no nuts. Measure post corners
  (target <=4.7 mm) and screw heads. One nonconductive collar per post under
  PCB: 5.0 ID, 6.0 OD, 5.1 high, 0.5 wall, all mm. For the slim USB
  alternative use 6 mm posts and 3.1 mm high collars instead. Power both
  halves via USB; no cell under the PCB. The print pack is for 8 mm only.
- Stack in mm: 1.2 deck / 1.3 gap / 1.6 PCB / 5.1 gap / 1.6 base.
  The gap is not allowable battery thickness. Test an inert dummy including
  tape, lead routing, insulation, solder tails, tolerances and expansion room.
  Never compress the cell. Use protected compatible 1S cells at nice!nano
  B+/B- only after verifying polarity and charge current. No battery switch;
  reset does not isolate the battery. Verify USB first, then BLE in final stack.

## Firmware and checks

`firmware/` is inside the KiCad project. `config/west.yml` pins ZMK to
`edf5c0814fd3ea202e43aad2d68fd32e882a518c`. `build.yaml` specifies
`nice_nano_v2` and `corne_left` / `corne_right`; left is central. Use stock
Corne COL2ROW, rows D4/5/6/7, outer-to-inner columns D21/20/19/18/15/14.
No custom keymap or prebuilt UF2 here. Check the pinned
[base layer](https://github.com/zmkfirmware/zmk/blob/edf5c0814fd3ea202e43aad2d68fd32e882a518c/app/boards/shields/corne/corne.keymap)
before changing legends. Shift punctuation assumes a US host layout.

Run from the repository root with Python, `sexpdata` and `shapely>=2`:

```text
python verify_matrix.py
python corne-wireless-reversible-revB/check_caps.py 18 18 27
```

Baseline: 0 mismatched scans out of 2,097,152 per hand. Minimum cap gap
1.050 mm, closest thumb neighbour 1.201 mm. These are connectivity and 2D
envelope checks only. Four 4 mm screw heads per half project under caps;
check real bottom-out, return, wobble and plate retention. Also check USB
access and both header orientations. No completed physical build or firmware
flash has been confirmed. Do not report simulation as physical validation.

For board edits, use KiCad 10 (B2 exports used 10.0.8). Run schematic ERC,
refill zones and run PCB DRC with schematic parity, then both checks above.
Previous B2 reports had no ERC errors, DRC violations or unconnected pads.
Re-export affected plots/drills, inspect them in a Gerber viewer, and keep
plate CAD, printable pack, renders and instructions aligned with any change.
Do not regenerate hardware just to update a visual finish.

## Pebble sources and outputs

Use Python 3.12, CadQuery 2.8 and Arial Bold as in the original Windows
environment. Font substitution can alter engraving size; inspect glyphs.
Run only the generators for the outputs you intend to replace:

```text
python -B assets/keycaps/pebble.py
python -B assets/keycaps/calibration.py
python -B assets/keycaps/sets.py
```

- `pebble.py`: common CAD and fit A blank STEP/STL. 18 x 18 mm 1u,
  27 x 18 mm centred 1.5u on SW21, raised homing bars on F/J (SW14 each).
  Boss OD 5.30 mm, cross span 4.25 mm, 3.10 mm total depth including a
  0.20 mm tapered entrance. Retain rounded corners and root fillet.
- The builder confirmed the one-dot sample fits. Use only **A, 1.225 mm**
  (`SLOT` in `pebble.py`). `calibration.py` reproduces that sample for
  retesting if the print process changes. Only the sample has a dot.
- `sets.py`: two production ZIPs in `sets/A-1dot-1.225mm`. Blank = 3 models,
  order 38/2/2. QWERTY = 42 files, one each. Only A-Z and five paired
  punctuation caps are engraved; modifiers and thumbs blank. Letters and Shift
  symbols are upper left with a 2.4 mm left inset. Base punctuation sits
  1.5 mm below the horizontal midline, centred under its Shift glyph.
  Recesses have solid floors at Z=4.90 mm, not raised or shine-through.
  Do not scale the whole part to tune fit.
- After changing the individual models or archives, run `python -B assets/batches.py`
  with CadQuery and trimesh to rebuild the 8 mm print ZIP, both 12-collar
  STLs and `B2-MJF-47caps-24collars.stl`. The latter excludes plates: check
  71 loose watertight shells, 4 mm spacing, 42 QWERTY + 3/1/1 blank spares
  and 12 collars per height. The alternative `-4plates.stl` adds two identical
  tops and two identical bases above those parts (75 shells, 4 mm vertical gaps).
  Confirm the vendor accepts loose parts.
- Validate ZIP integrity, read STEP files back as one valid solid apiece,
  section at Z=1 mm for slot width and Z=3.75 mm for absence of ID dots.
  Check F/J bars, 31 engraved and 11 blank positions per QWERTY set.
  The paired symbols and thin socket walls may be below general MJF feature
  guidelines; verify printed samples, not just CAD.
- `assets/keycaps/sets/preview.png` and `individual.png` show the shared
  exterior of the sets. Light recesses illustrate optional contrasting fill.
  `assets/render/keyboard.html` embeds simplified blank meshes, not CAD.
  In a local WebGL browser, `#photo0`, `#photo2`, `#photo4` show assembled,
  exploded and underside respectively. `materials.html` needs its adjacent
  WebP sheets. These previews are static exports, not updated by the CAD
  scripts. Never use viewer meshes for manufacturing.

Keep only current deliverables in Git. Check relative links, inspect rendered
previews and `git diff --check`; exclude virtual environments, transient
renders, session files, build outputs and local KiCad state. Preserve prior
work unless explicitly asked to replace it.
