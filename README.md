# Corne Wireless B2 - build guide

Build one 42-key wireless split keyboard with Kailh Choc V2 Reds, two
nice!nano v2 controllers, flat reversible plates and **8 mm M2 standoffs**.
This is a prototype. Check one switch, one collar and the battery space
with your actual parts before ordering the full set.

![Corne B2 with black Pebble keycaps and black PCBs](assets/render/keyboard-black.png)

[Plate and collar print pack](assets/B2-printable-8mm.zip) |
[PCB Gerbers](assets/gerbers/B2-pcb-1.6mm.zip) |
[Assembly specifications](assets/ASSEMBLY.txt) |
[Full 3D viewer](assets/render/keyboard.html) |
[Compare plate finishes](assets/render/materials.html) |
[Single-key viewer](assets/render/choc-v2.html)

Download the repo and open the HTML files locally in a WebGL browser.
The full viewer shows black [Pebble keycaps](assets/keycaps/pebble.png): 38 standard,
two homing keys and two 1.5u thumbs. Select **Mounts** to see the support collars in gold.

## Pebble keycaps

![Blank and QWERTY Pebble sets with paired punctuation](assets/keycaps/sets/preview.png)

[Calibration pack](assets/pebble-17-step.zip) |
[Inspect each keycap](assets/keycaps/sets/individual.png) |
[Choose a socket size and order a set](assets/keycaps/sets/README.md)

Choose one ZIP matching your best-fitting calibration cap. The dot count in
the filename identifies the socket width; the finished caps have no ID dots.
For blank sets, order the quantities in the filenames (38 + 2 + 2).
For QWERTY, order one of each of the 42 files. Only A-Z and the five punctuation
keys are engraved. Letters stay at the top left. On punctuation keys,
the Shift symbol sits above the unshifted character.
All other keys, including the six thumbs, are blank.
The preview highlights the engravings for clarity;
a single-colour print needs separate paint fill for contrasting text.

## 1. Check the fit

1. Print the [two-page A4 template](assets/render/fit-check-A4.pdf) at **100% / Actual size**. The calibration line must measure 100 mm.
2. Measure a standoff across its **widest corners**, not the flats. Target 4.7 mm or less. The M2 designation describes the thread, not the outside width.
3. Print [one test collar](assets/supports/collar-for-8mm.stl) upright, with the hole vertical. It should slide freely over the standoff without forcing it. Check the slicer preview for a continuous 0.5 mm wall.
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
| `collars-for-8mm-10pcs-print-1.stl` | 1 | Ten separate 5.1 mm tall collars, five per half |

**Print the collar batch once, not ten times.** If ordering from a service
that requires one part per file, use the [single collar](assets/supports/collar-for-8mm.stl)
with quantity 10 instead. The [batch STL](assets/supports/collars-for-8mm-10pcs.stl)
is also available separately.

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
| 10 | M2 x 8 mm female-to-female hex standoffs |
| 20 | M2 x 3 mm Phillips screws, two per standoff; no nuts |
| 2 | Compatible protected single-cell 3.7 V LiPos, plus insulation and strain relief |

Keep the 6 mm posts aside. Their [shorter collars](assets/supports/collar-for-6mm.stl)
are for a different stack **without a battery below the PCB**. Never mix lengths.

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
              [#]              5.1 mm gap below PCB
  =============|=============  Bottom plate (1.6 mm)
               |
       M2 x 3 mm screw

  # = one 8 mm threaded metal standoff between the two plates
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

## 8. Fit the batteries and finish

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
