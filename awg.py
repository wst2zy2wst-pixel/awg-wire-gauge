"""Nominal solid round AWG geometry. Run with Python 3.8+ to print the CSV."""
import csv
import math
import sys
from typing import NamedTuple


class Wire(NamedTuple):
    awg: str
    diameter_mm: float
    diameter_in: float
    area_mm2: float


def _row(n):
    label = f"{1-n}/0" if n < 0 else str(n)
    d = 0.127 * 92 ** ((36 - n) / 39)
    return Wire(label, d, d / 25.4, math.pi * d * d / 4)


CHART = tuple(_row(n) for n in range(-3, 41))
_BY_LABEL = {w.awg: w for w in CHART}
_BY_LABEL.update({"1/0": CHART[3], "00": CHART[2], "000": CHART[1], "0000": CHART[0]})


def dimensions(gauge):
    """Look up a gauge by label, e.g. 12, '4/0' or '0000'."""
    try:
        return _BY_LABEL[str(gauge).strip()]
    except KeyError:
        raise ValueError("Expected an AWG label from 4/0 through 40") from None


def nearest_area(mm2):
    """Closest absolute area, choosing the larger conductor on an exact tie."""
    if isinstance(mm2, bool) or not isinstance(mm2, (int, float)) or not (
        CHART[-1].area_mm2 <= mm2 <= CHART[0].area_mm2
    ):
        raise ValueError("Area must be within the unrounded chart range in mm²")
    return min(CHART, key=lambda w: abs(w.area_mm2 - mm2))


def write_csv(stream):
    writer = csv.writer(stream)
    writer.writerow(["AWG", "Diameter (mm)", "Diameter (in)", "Area (mm^2)"])
    for w in CHART:
        values = [f"{x:.{places}f}".rstrip("0").rstrip(".")
                  for x, places in zip(w[1:], (6, 7, 8))]
        writer.writerow([w.awg, *values])


if __name__ == "__main__":
    sys.stdout.reconfigure(newline="")
    write_csv(sys.stdout)
