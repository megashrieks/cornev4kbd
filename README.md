# Corne Wireless B2 - build guide

Build one 42-key wireless split keyboard with Kailh Choc V2 Reds, two
nice!nano v2 controllers and flat reversible plates. Choose the **8 mm
battery build** or the **6 mm slim USB-powered build** below.
This is a prototype. Check one switch, one collar and the battery space
with your actual parts before ordering the full set.

![Corne B2 with black Pebble keycaps and black PCBs](assets/render/keyboard-black.png)

[8 mm plate and collar print pack](assets/B2-printable-8mm.zip) |
[PCB Gerbers](assets/gerbers/B2-pcb-1.6mm.zip) |
[Assembly specifications](assets/ASSEMBLY.txt) |
[Full 3D viewer](assets/render/keyboard.html) |
[Compare plate finishes](assets/render/materials.html) |
[Single-key viewer](assets/render/choc-v2.html)

Download the repo and open the HTML files locally in a WebGL browser.
The full viewer shows black [Pebble keycaps](assets/keycaps/pebble.png): 38 standard,
two homing keys and two 1.5u thumbs. Select **Mounts** to see the support collars in gold.

## Single-file MJF order (both standoff heights)

Upload **one** MJF file, quantity **1**, in mm at 100% scale. Both replace
the separate keycap and collar orders below.

| MJF batch | Plates to order separately |
| --- | --- |
| [75 parts: caps, collars and all four plates](assets/B2-MJF-47caps-24collars-4plates.stl) | None |
| [71 parts: caps and collars](assets/B2-MJF-47caps-24collars.stl) | Two top and two bottom plates |

The 75-part file stacks two 1.2 mm tops and two 1.6 mm bases above the caps.
Keep the layers separate; do not drop all parts to the bed. Confirm the
supplier can keep the thin plates flat. Flip one top and base for the right hand.

| Parts in the file | Installed | Spares or alternatives |
| --- | ---: | --- |
| 47 one-dot fit keycaps | 42 QWERTY | 3 blank 1u, 1 blank homing, 1 blank thumb |
| 12 tall collars (5.1 mm) | 10 for 8 mm posts | 2 spare |
| 12 short collars (3.1 mm) | 10 for 6 mm posts | 2 spare |

Expect **75 or 71 separate shells**, not a single connected object. The parts
are spaced 4 mm apart without tabs. Confirm the shop accepts loose parts,
will recover all 24 small collars and will clear powder from the sockets
and legends. Do not merge shells or resize to fit. Use the test cap's
material and finish for the whole batch. If the shop requires separate
files, use the individual models below instead.

## Pebble keycaps

![Blank and QWERTY Pebble sets with paired punctuation](assets/keycaps/sets/preview.png)

[Blank STEP set](assets/keycaps/sets/A-1dot-1.225mm/A-1dot-1.225mm-blank.zip) |
[QWERTY STEP set](assets/keycaps/sets/A-1dot-1.225mm/A-1dot-1.225mm-qwerty.zip) |
[Inspect each keycap](assets/keycaps/sets/individual.png) |
[Ordering guide](assets/keycaps/sets/README.md)

Both sets use the **1.225 mm slot** that fit in the one-dot test.
Finished caps have no ID dots. For individual orders, choose one ZIP for both halves.
For blank sets, order the quantities in the filenames (38 + 2 + 2).
For QWERTY, order one of each of the 42 files. Only A-Z and the five punctuation
keys are engraved. Letters stay at the top left. On punctuation keys,
the Shift symbol sits above the unshifted character.
All other keys, including the six thumbs, are blank.
The preview highlights the engravings for clarity;
a single-colour print needs separate paint fill for contrasting text.

## Choose your configuration

Both builds use the same B2 PCBs, plates, switches, firmware and 20 M2 x 3 mm
screws. The threaded standoff connects the plates. The printed collar slides
over it **below the PCB** to support the board. You need both parts.

| For both halves | 8 mm - battery build (default) | 6 mm - slim USB build |
| --- | --- | --- |
| Female-to-female hex standoffs | 10 x M2 x 8 mm | 10 x M2 x 6 mm |
| Printed collars (5 per half) | 10 x 5.1 mm tall | 10 x 3.1 mm tall |
| Single collar to order | [STEP](assets/supports/collar-for-8mm.step) / [STL](assets/supports/collar-for-8mm.stl) | [STEP](assets/supports/collar-for-6mm.step) / [STL](assets/supports/collar-for-6mm.stl) |
| Collar-only batch (10 + 2 spares) | [12 tall collars](assets/supports/collars-for-8mm-12pcs.stl) | [12 short collars](assets/supports/collars-for-6mm-12pcs.stl) |
| Nominal gap below PCB | 5.1 mm | 3.1 mm |
| Outside plate to outside plate, excluding screws and feet | 10.8 mm | 8.8 mm |
| Power | One protected cell per half after fit checks | USB power to each half; no cell below PCB |

### 8 mm: battery build

Use the tall collars from the combined order or the
[8 mm print pack](assets/B2-printable-8mm.zip), not both. Follow sections 1-7 on USB first.
Before buying cells, check the available space with a dummy as described in
section 8. The 5.1 mm gap is **not** the maximum battery thickness.

### 6 mm: slim USB build

Use the same plates, but **skip the collar batch in the ZIP**. Fit ten
[3.1 mm collars](assets/supports/collar-for-6mm.step) instead. Follow
sections 1-7. Before tightening the base, check clearance under the sockets,
diodes, header pins and solder joints. If anything touches, stop; do not
force the base closed. Fit feet taller than the bottom screw heads.

Skip section 8. Power both halves via USB; the halves still communicate
wirelessly. No alternate battery location has been verified for this build.

**Trying both heights?** Keep the two collar heights separate. Disconnect power
and remove any under-board battery before switching to 6 mm. Swap all ten
posts and collars together, reuse the screws and repeat the dry-fit checks.

## 1. Check the fit

1. Print the [two-page A4 template](assets/render/fit-check-A4.pdf) at **100% / Actual size**. The calibration line must measure 100 mm.
2. Measure a standoff across its **widest corners**, not the flats. Target 4.7 mm or less. The M2 designation describes the thread, not the outside width.
3. Print one test collar from the selected column above. Use nonconductive plastic such as unfilled PA12 nylon. Confirm the printer can resolve a continuous 0.5 mm wall. The 5 mm bore should slide freely over the post; the 6 mm outside diameter should support the PCB.
4. Check that a switch clips into a 14.1 mm square opening in a 1.2 mm test plate. Test the keycap through its full travel beside a screw head. The drawing assumes a 4 mm diameter, 1.2 mm high head; measure yours.

## 2. Order the PCBs and make the mechanical parts

Order **two copies of the [B2 PCB Gerber ZIP](assets/gerbers/B2-pcb-1.6mm.zip)**.
Select 1.6 mm, two-layer FR4, 1 oz copper, mask and silkscreen on both
sides. Choose black solder mask and white silkscreen to match the renders.
Check that the manufacturer's preview shows the five 5.1 mm mounting
holes and 42 unplated guide slots per board. Do not mirror the design.

For printed plates, unzip the [8 mm print pack](assets/B2-printable-8mm.zip).
Use millimeters, 100% scale and nonconductive plastic. Lay the plates flat.

| File in the ZIP | Copies to print | Result |
| --- | ---: | --- |
| `top-print-2.stl` | 2 | Two 1.2 mm switch plates |
| `bottom-print-2.stl` | 2 | Two 1.6 mm bases |
| `collars-for-8mm-12pcs-print-1.stl` | 1 for 8 mm only, unless already ordered | Twelve 5.1 mm collars, five per half plus two spares |

**Skip the entire print pack for the 75-part batch, or just the collars for the 71-part batch.** For a service
that requires one part per file, use the matching single collar above
with quantity 10 (or 12 with spares).

Alternatively, order two each of the unplated FR4 [top](assets/gerbers/B2-top-1.2mm.zip)
and [bottom](assets/gerbers/B2-bottom-1.6mm.zip) profiles, or use the
[DXF/STEP files](assets/plates). These replace the printed plates. You still
need the ten insulating collars. Do not use metal or copper-clad plates.

## 3. Gather parts for both halves

| Quantity | Part |
| ---: | --- |
| 42 | Kailh Choc V2 Red `CPG135301D01` switches |
| 42 | Kailh **Choc** `CPG135001S30` hot-swap sockets, not MX sockets |
| 42 | `1N4148W` SOD-123 diodes |
| 40 + 2 | 1u caps and centered 1.5u thumbs with MX-cross stems |
| 2 | `TS-1088R-02026` reset buttons |
| 2 | nice!nano v2 controllers |
| 4 + 48 | 12-position round-pin socket strips and matching pins, 2.54 mm pitch |
| 10 | M2 female-to-female hex standoffs, all 8 mm or all 6 mm |
| 10 | Insulating collars matching the chosen standoffs, from section 2 or the table above |
| 20 | M2 x 3 mm Phillips screws, two per standoff; no nuts |
| 2 | Battery build only: compatible protected single-cell 3.7 V LiPos, plus insulation and strain relief |

Have a soldering iron, solder, flux, tweezers, multimeter, Phillips driver,
calipers and a USB-C data cable ready.

## 4. Identify each hand before soldering

Keep USB pointing away from you. Flip one bare PCB and both of its plates
for the right hand. Label the parts so you do not build two left halves.

| | Left | Right |
| --- | --- | --- |
| Keys, reset and controller | Front `LEFT / A` | Back `RIGHT / B` |
| Sockets and diodes | Back | Front |
| Header pads | 1-24 | 101-124 |
| ZMK shield | `corne_left` | `corne_right` |

**With the key side up**, count the four vertical header columns from
the left. Fit **only columns 1 and 3**, inside the printed boxes, 15.24 mm
apart. Check against the filled holes on the A4 template. The other pair
can short the controller supply to ground.

## 5. Solder and inspect each half

1. Leave USB, battery and controller disconnected. On the underside, solder 21 diodes. Match each cathode stripe to the bar on that face.
2. Seat the 21 hot-swap sockets in their holes and solder both contacts. Keep the unused pads on the key side bare. See the [single-key illustration](assets/render/choc-v2.png).
3. On the key side, solder the reset button and two selected socket strips. Fit matching pins to the controller, excluding the separate battery holes.
4. With the controller removed, check that VCC is not shorted to ground and that reset connects RST to ground only while pressed. Inspect for bridges.
5. Insert the controller components-up, USB facing away. Do not connect the battery yet.

## 6. Assemble the plates and collars

![Exploded keyboard with black Pebble keycaps and black PCBs](assets/render/keyboard-black-exploded.png)

```text
       M2 x 3 mm screw
               |
  =============|=============  Top plate (1.2 mm)
               #               1.3 mm gap
  -------------#-------------  PCB (1.6 mm), post passes through
              [#]              Insulating collar around the post
              [#]              5.1 mm (8 mm post) or 3.1 mm (6 mm post)
  =============|=============  Bottom plate (1.6 mm)
               |
       M2 x 3 mm screw

  # = one threaded metal standoff between the two plates
```

1. Attach five standoffs to the underside of each top plate using five screws from above. Leave them slightly loose for alignment.
2. Pass the posts through the five large PCB holes. Keep the controller and reset button in the open bay.
3. Insert switches through the plate, starting at opposite corners. Check that pins are straight and **support each socket from behind** as you press.
4. Turn the assembly over. Slide **one collar over each exposed post** until it rests against the underside of the PCB. The collar sits between PCB and base, not above the PCB or under a screw head.
5. Dry-fit the base with five more screws. Check that all five collars support the PCB without bending it. Do not tighten screws to force a gap closed.
6. Fit the caps, with the long thumb on `SW21`. Press every key fully, especially those beside screw heads. Check return travel, USB access and reset.

## 7. Flash and test over USB

1. Use the [firmware configuration](corne-wireless-reversible-revB/firmware) with the [ZMK build guide](https://zmk.dev/docs/development/local-toolchain/build-flash). The repo contains configuration, not prebuilt firmware. Build `nice_nano_v2` once for each shield in [build.yaml](corne-wireless-reversible-revB/firmware/build.yaml).
2. Connect one controller at a time with a USB data cable. Double-tap reset to enter its UF2 bootloader, then copy the matching left or right `.uf2` to the mounted drive.
3. Power both halves via USB and reset them together to pair. The left half is central. Test all 42 keys and combinations across both hands before adding batteries.

## 8. Fit the batteries and finish (8 mm only)

1. Disconnect USB. Remove the base, keeping the collars in place. Check the [underside layout](assets/render/keyboard-underside.png) with an inert dummy matching the actual protected cell and leads.
2. The available gap is **5.1 mm**, not the maximum cell thickness. Account for tape, insulation, solder tails, manufacturing tolerances and expansion. The pictured 12 x 30 x 3 mm cell is illustrative. Do not clamp a cell or use it as PCB support.
3. Confirm polarity and charging compatibility with the [nice!nano documentation](https://nicekeyboards.com/docs/nice-nano/). Connect each battery to its module's `B+` and `B-`, not the header pads. There is no power switch; reset does not disconnect the cell.
4. Secure the cell to the inside of the base under the controller. Insulate the contacts, protect the PCB edge and strain-relieve the leads. Keep wires clear of the posts and screw heads. Refit the base only if it seats freely.
5. Fit optional rubber feet taller than the lower screw heads. Pair the left half with your computer over Bluetooth and test both halves without USB.

See [assembly notes and credits](assets/ASSEMBLY.txt) for detailed tolerances,
source drawings and licensing. The [KiCad source](corne-wireless-reversible-revB)
retains the Rev B directory name; use the **B2** fabrication files above.
For design decisions, regeneration commands and outstanding prototype checks,
see the [engineering handoff](AGENTS.md).
