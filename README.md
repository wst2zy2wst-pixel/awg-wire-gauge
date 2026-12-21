**[Live AWG to mm² converter](https://awgtools.com/) · Printable gauge charts ([A4 PDF](https://awgtools.com/assets/awg-a4.pdf) / [US Letter PDF](https://awgtools.com/assets/awg-letter.pdf))**

# AWG wire gauge data and converter

A small Python reference implementation and a [44-row CSV](awg-chart.csv) for the [AWG Tools conversion chart](https://awgtools.com/wire-gauge-chart/). Use the CSV in a spreadsheet or import the module without installing dependencies.

For a quick lookup, **12 AWG ≈ 3.309 mm²** with a nominal diameter of **2.053 mm**. [Jump to all 44 sizes](#awg-conversion-chart). Print the PDF at 100% and check its 50 mm scale bar before comparing sizes.

## Examples

```python
from awg import dimensions, nearest_area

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

Run with Python 3.8 or later in this directory.

```sh
python3 -m unittest -v
python3 awg.py > generated.csv
```

Tests cover the gauge endpoints, aliases, all 44 round trips, invalid input and byte-for-byte CSV reproducibility. Use the [interactive converter](https://awgtools.com/) to explore individual sizes.

## AWG conversion chart

The [CSV](awg-chart.csv) and table use the same precision. The row labeled 0 is also called 1/0. These are nominal conductor dimensions, not ampacity ratings.

| AWG | Diameter (mm) | Diameter (in) | Area (mm²) |
| --- | ---: | ---: | ---: |
| 4/0 | 11.684 | 0.46 | 107.21930258 |
| 3/0 | 10.404902 | 0.4096418 | 85.02877257 |
| 2/0 | 9.265833 | 0.3647966 | 67.43088224 |
| 0 | 8.251463 | 0.3248607 | 53.47512073 |
| 1 | 7.34814 | 0.2892968 | 42.40769871 |
| 2 | 6.543707 | 0.2576263 | 33.63083402 |
| 3 | 5.82734 | 0.2294228 | 26.67046389 |
| 4 | 5.189396 | 0.2043069 | 21.15063943 |
| 5 | 4.621291 | 0.1819406 | 16.77321962 |
| 6 | 4.115378 | 0.1620228 | 13.30176789 |
| 7 | 3.66485 | 0.1442854 | 10.54878151 |
| 8 | 3.263643 | 0.1284899 | 8.36556406 |
| 9 | 2.906358 | 0.1144236 | 6.63419391 |
| 10 | 2.588187 | 0.1018971 | 5.26115495 |
| 11 | 2.304847 | 0.090742 | 4.17228556 |
| 12 | 2.052525 | 0.0808081 | 3.30877288 |
| 13 | 1.827827 | 0.0719617 | 2.62397618 |
| 14 | 1.627727 | 0.0640837 | 2.08090772 |
| 15 | 1.449532 | 0.0570682 | 1.65023484 |
| 16 | 1.290846 | 0.0508207 | 1.30869573 |
| 17 | 1.149531 | 0.0452571 | 1.0378429 |
| 18 | 1.023687 | 0.0403027 | 0.82304683 |
| 19 | 0.91162 | 0.0358905 | 0.65270581 |
| 20 | 0.811821 | 0.0319615 | 0.51761924 |
| 21 | 0.722947 | 0.0284625 | 0.41049072 |
| 22 | 0.643803 | 0.0253466 | 0.32553394 |
| 23 | 0.573323 | 0.0225718 | 0.25816015 |
| 24 | 0.510559 | 0.0201008 | 0.20473031 |
| 25 | 0.454666 | 0.0179002 | 0.16235852 |
| 26 | 0.404892 | 0.0159406 | 0.12875616 |
| 27 | 0.360567 | 0.0141955 | 0.10210827 |
| 28 | 0.321094 | 0.0126415 | 0.08097554 |
| 29 | 0.285942 | 0.0112576 | 0.06421652 |
| 30 | 0.254639 | 0.0100252 | 0.05092602 |
| 31 | 0.226763 | 0.0089277 | 0.04038617 |
| 32 | 0.201938 | 0.0079503 | 0.03202769 |
| 33 | 0.179831 | 0.00708 | 0.02539911 |
| 34 | 0.160144 | 0.0063049 | 0.02014241 |
| 35 | 0.142612 | 0.0056147 | 0.01597366 |
| 36 | 0.127 | 0.005 | 0.01266769 |
| 37 | 0.113097 | 0.0044526 | 0.01004593 |
| 38 | 0.100716 | 0.0039652 | 0.00796679 |
| 39 | 0.08969 | 0.0035311 | 0.00631795 |
| 40 | 0.079871 | 0.0031445 | 0.00501036 |

## License

The [MIT license](LICENSE) covers this repository, including the generated table. The website source and branding are outside its scope.

See also: [12V DC Voltage Drop Calculator](https://github.com/wst2zy2wst-pixel/12v-dc-voltage-drop-calculator) to compare voltage loss across wire gauges for a given current and cable run.
