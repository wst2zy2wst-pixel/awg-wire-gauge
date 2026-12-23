**[Live AWG to mm² converter](https://awgtools.com/) · Printable gauge charts ([A4 PDF](https://awgtools.com/assets/awg-a4.pdf) / [US Letter PDF](https://awgtools.com/assets/awg-letter.pdf))**

# AWG wire gauge data and converter

A small Python reference implementation and a [44-row CSV](https://github.com/wst2zy2wst-pixel/awg-wire-gauge/blob/main/awg-chart.csv) for the [AWG Tools conversion chart](https://awgtools.com/wire-gauge-chart/). Use the CSV in a spreadsheet or import the module without installing dependencies.

For a quick lookup, **12 AWG ≈ 3.309 mm²** with a nominal diameter of **2.053 mm**. [View all 44 sizes](https://awgtools.com/wire-gauge-chart/). Print the PDF at 100% and check its 50 mm scale bar before comparing sizes.

## Install

```sh
python -m pip install awg-wire-gauge
```

Requires Python 3.8 or later. The converter has no runtime dependencies.

## Examples

```python
from awg_wire_gauge import dimensions, nearest_area

wire = dimensions(12)
print(round(wire.diameter_mm, 3))  # 2.053
print(round(wire.area_mm2, 3))     # 3.309
print(dimensions("0000").awg)     # 4/0
print(nearest_area(2.5).awg)       # 13
```

Keep the original metric input when passing it to another calculation. A 2.5 mm² area is close to 13 AWG, whose nominal area is about 2.624 mm². The two values differ by roughly 5%.

## Geometry

For gauge index `n`, diameter in mm is `0.127 × 92^((36 − n) / 39)`. Divide by 25.4 for inches. The area in mm² is `π × diameter_mm² / 4`. Compute the area before rounding.

| AWG label | Alternate input | Formula index |
| --- | --- | --- |
| 4/0 | 0000 | −3 |
| 3/0 | 000 | −2 |
| 2/0 | 00 | −1 |
| 0 | 1/0 | 0 |
| 1 through 40 | integer or string | same as label |

Import the AWG column as text to preserve slash labels. The CSV rounds diameter to 6 decimals in mm and 7 in inches, and area to 8 decimals. The reverse lookup uses unrounded values and rejects inputs outside the chart range. It minimizes absolute area difference.

See [NBS Handbook 100, Copper Wire Tables](https://nvlpubs.nist.gov/nistpubs/Legacy/hb/nbshandbook100.pdf#page=28) for the gauge series. The CSV is calculated directly from the formula. These dimensions describe a nominal solid round conductor. They exclude insulation, stranding effects, current ratings and installation guidance.

## Reproduce the data

Export the same 44 rows from the installed package. The command `awg-wire-gauge` also writes the chart to standard output.

```sh
python -m awg_wire_gauge > generated.csv
```

Tests cover the gauge endpoints, aliases, all 44 round trips, invalid input and byte-for-byte CSV reproducibility. Use the [interactive converter](https://awgtools.com/) to explore individual sizes.
