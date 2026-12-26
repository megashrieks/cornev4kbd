# Pebble keycaps for Corne B2

**One keyboard = 42 caps.** For QWERTY with five blank spares and both
collar heights, order the [71-part MJF STL](../../B2-MJF-47caps-24collars.stl)
or the [75-part version with all four plates](../../B2-MJF-47caps-24collars-4plates.stl)
once instead of these ZIPs. See the [build guide](../../../README.md) for contents.

For individual orders, choose either the blank or the QWERTY ZIP.
Both halves use the same socket fit. Each ZIP contains individual STEP files
in millimetres, not a single assembled keyboard.

## 1. Choose the legends

[Blank ZIP](A-1dot-1.225mm/A-1dot-1.225mm-blank.zip) |
[Engraved QWERTY ZIP](A-1dot-1.225mm/A-1dot-1.225mm-qwerty.zip)

Both use **fit A (1.225 mm MX cross slot)**. Only the successful
[one-dot test cap](../calibration/A-1.225mm-qty2.step) has an underside dot.
It is not part of the 42-cap order. If changing supplier, material or finish,
retest the sample on several switches. Check that it seats without force,
stays on and returns freely.

## 2. Set quantities

### Blank ZIP: 3 files

| File | Per half | Order for both halves |
|---|---:|---:|
| `1u-qty38.step` | 19 | 38 |
| `1u-homing-qty2.step` | 1 | 2 |
| `1.5u-thumb-qty2.step` | 1 | 2 |
| **Total** | **21** | **42** |

The raised bars go on F and J. The long caps go on Space and Enter.

### QWERTY ZIP: 42 files

**Order one of each file.** The table is a breakdown, not additional quantities.
If the vendor merges identical blank models, use the totals below.

| Cap | Quantity |
|---|---:|
| Letters A-Z except F and J | 24 |
| F and J with raised homing bars | 2 |
| Paired punctuation | 5 |
| Blank 1u: Tab, Ctrl, Shift, Backspace, Esc, GUI, Lower, Raise, Alt | 9 |
| Blank 1.5u: Space, Enter | 2 |
| **Total** | **42** |

The legends are recessed, not cut through. On a US QWERTY layout the
top-left mark is the Shift symbol. The base character is centred directly
under it, 1.5 mm below the key's midline:

![The five punctuation keys with Shift legends above](punctuation.png)

| File | Base | Shift |
|---|---|---|
| `1u-SEMI.step` | `;` | `:` |
| `1u-QUOTE.step` | `'` | `"` |
| `1u-COMMA.step` | `,` | `<` |
| `1u-DOT.step` | `.` | `>` |
| `1u-SLASH.step` | `/` | `?` |

![Blank and engraved keyboard comparison](preview.png)

[Inspect all 42 caps](individual.png). Labels beneath the caps are for
identification only. The light colour in the recesses illustrates paint fill;
plain black nylon prints black throughout.

## 3. Before paying

1. Extract the chosen ZIP. Upload at **100% scale in mm**, one solid per file.
   Check that a 1u is 18 x 18 mm and a 1.5u is 27 x 18 mm.
2. Use the same supplier, material, process and finish as your successful
   test. For MJF PA12, request complete powder removal from the sockets and
   recesses. Ask before allowing automatic resizing or wall thickening.
3. Confirm the supplier can resolve the small punctuation and thin socket
   walls. A plain calibration cap tests fit, not legend quality. Inspect a
   printed punctuation sample if readability matters.
4. Check the order total is **42**, unless deliberately adding spares.
