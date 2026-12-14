"""Run with Python 3.10+ and sexpdata. Checks assigned PCB nets, not copper continuity."""

import sys
from collections import defaultdict
from pathlib import Path

import sexpdata


def children(node, tag):
    return [v for v in node if isinstance(v, list) and str(v[0]) == tag]


def field(node, tag):
    return children(node, tag)[0][1]


STATES = 1 << 21
ALL = (1 << STATES) - 1


def pressed(index):
    # Bit n represents chord n. Build alternating runs of released/pressed states.
    if index < 3:
        pattern = bytes([(0xAA, 0xCC, 0xF0)[index]])
    else:
        size = 1 << (index - 3)
        pattern = bytes(size) + b"\xff" * size
    return int.from_bytes(pattern * (STATES // 8 // len(pattern)), "little")


KEYS = [pressed(i) for i in range(21)]
EXPECTED = {(i % 3, i // 3) if i < 18 else (3, i - 15): key
            for i, key in enumerate(KEYS)}
HEADER = {4: 7, 5: 8, 6: 9, 7: 10, 14: 15, 15: 16, 18: 17, 19: 18, 20: 19, 21: 20}


def scan(parts, right, aliases):
    panel = "U2" in parts
    face = "F.Cu" if right and not panel else "B.Cu"

    def net(ref, pin):
        pads = [p for p in children(parts[ref], "pad")
                if p[1] == str(pin) and field(p, "layers") in (face, "*.Cu")]
        names = {children(p, "net")[0][-1] for p in pads}
        if len(names) != 1:
            raise ValueError(f"{ref}.{pin} on {face}: {names}")
        return names.pop()

    def gpio(alias):
        if panel:
            return net("U2" if right else "U1", HEADER[alias])
        return net("U1", HEADER[alias] + (100 if right else 0))

    edges = []
    for i, mask in enumerate(KEYS, 22 if right and panel else 1):
        a, b = (net(f"SW{i}", p) for p in (1, 2))
        edges.extend([(a, b, mask), (b, a, mask)])
        edges.append((net(f"D{i}", 2), net(f"D{i}", 1), ALL))

    failures = 0
    for col, alias in enumerate(aliases):
        high = defaultdict(int)
        high[gpio(alias)] = ALL
        # Propagate each driven column through closed switches and forward diodes.
        changed = True
        while changed:
            changed = False
            for src, dst, mask in edges:
                value = high[dst] | (high[src] & mask)
                if value != high[dst]:
                    high[dst] = value
                    changed = True
        for row in range(4):
            physical = 5 - col if right else col
            failures |= high[gpio(4 + row)] ^ EXPECTED.get((row, physical), 0)
    return failures.bit_count(), sum((failures >> (1 << i)) & 1 for i in range(21))


def verify(path):
    board = sexpdata.loads(path.read_text(encoding="utf-8"))
    parts = {}
    for f in children(board, "footprint"):
        fields = children(f, "property") + children(f, "fp_text")
        ref = next(p[2] for p in fields if str(p[1]).lower() == "reference")
        parts[ref] = f
    reversible = any(p[1] == "101" for p in children(parts["U1"], "pad"))
    panel = "U2" in parts
    stock = panel or parts["U1"][1] == "Corne:NiceNano_AB"
    profiles = [("stock", [21, 20, 19, 18, 15, 14])]
    if not stock:
        profiles.append(("remapped", [14, 21, 20, 19, 18, 15]))
    ok = True
    for right in range(1 + int(reversible or panel)):
        for label, order in profiles:
            bad, singles = scan(parts, right, order[::-1] if right else order)
            print(path.stem, "right" if right else "left", label,
                  f"{bad:,}/{STATES:,} mismatched scans; {singles}/21 wrong single keys")
            if (stock or label == "remapped") and bad:
                ok = False
    return ok


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    name = "corne-wireless-reversible-revB"
    boards = [Path(arg) for arg in sys.argv[1:]] or [root / name / f"{name}.kicad_pcb"]
    sys.exit(not all([verify(board) for board in boards]))
