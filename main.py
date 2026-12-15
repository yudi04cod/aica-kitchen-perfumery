#!/usr/bin/env python3
"""Aica Kitchen Perfumery — deterministic make.fun entry (stdlib only)."""
import os

TEXT = """Inspired-by La Vie Est Belle, 40 g bottle (original blend, public notes only):
Top: blackcurrant 0.6 g, pear 0.8 g. Heart: iris 1.2 g, jasmine 1.0 g, orange blossom 0.7 g. Base: praline accord 1.5 g, vanilla 1.4 g, patchouli 0.5 g, tonka 0.8 g. Carrier: perfumer's alcohol 31.5 g. Total: 40.0 g.
Mix: in a clean glass bottle on a kitchen scale, weigh base first, then heart, then top; add alcohol last. Cap and shake 30 seconds.
Macerate: store dark and cool 14 days, shake once daily for the first week, then rest 2 days. If cloudy, chill 1 hour and pour through a coffee filter into a spray bottle.
Safety: patch-test one dab inside the elbow and wait 24 hours; do not use if it itches, burns or reddens."""
LIMIT = 800


def main():
    if not 1 <= len(TEXT) <= LIMIT or len(TEXT) != 706:
        raise ValueError(f"entry length {len(TEXT)} outside 1..{LIMIT} or not pinned at 706")
    if "\t" in TEXT or "  " in TEXT:
        raise ValueError("entry must contain no tabs or double spaces")
    grams = (0.6, 0.8, 1.2, 1.0, 0.7, 1.5, 1.4, 0.5, 0.8, 31.5)
    if abs(sum(grams) - 40.0) > 1e-9 or "patch-test" not in TEXT:
        raise ValueError("ingredient grams must total 40.0 g and include the patch-test note")
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
