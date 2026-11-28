# standalones

A small collection of self-contained Python scripts. Each one runs on its own and does not depend on the others.

| Script | What it does | Needs |
|---|---|---|
| [`wetbulb.py`](wetbulb.py) | Estimates wet-bulb temperature and heat-stress risk from air temperature and humidity | Python 3 (standard library only) |
| [`van_schooten_machine.py`](van_schooten_machine.py) | Interactive model of Van Schooten's parabola-drawing linkage (1657) | `numpy`, `matplotlib` |
| [`recursivebubble.py`](recursivebubble.py) | Recursive bubble sort that records every intermediate state | Python 3 (standard library only) |
| [`csvp.py`](csvp.py) | Converts a text file of values, one per line, into a single-column CSV | Python 3 (standard library only) |

---

## wetbulb.py

Calculates the wet-bulb temperature from the dry-bulb (air) temperature and relative humidity, using Stull's (2011) empirical approximation. It then reports a heat-stress risk level.

The approximation is valid roughly for relative humidity of 5–99% and temperatures of -20 °C to 50 °C at sea-level pressure.

```bash
python3 wetbulb.py              # prompts for the values
python3 wetbulb.py 38 40        # 38 °C air temperature, 40% relative humidity
python3 wetbulb.py --f 100 40   # temperature given in Fahrenheit
```

Example output:

```
Input:  38.0°C dry bulb, 40.0% relative humidity
Wet bulb temperature: 27.0°C  (80.5°F)
Risk level: MODERATE: caution advised for outdoor exertion and vulnerable groups.
```

Risk levels are assigned by wet-bulb temperature:

| Wet-bulb temperature | Risk level |
|---|---|
| 35 °C and above | Extreme |
| 30.6 °C and above | Severe |
| 28 °C and above | High |
| 24 °C and above | Moderate |
| Below 24 °C | Low |

This is an illustrative calculator, not a substitute for official heat-health guidance.

---

## van_schooten_machine.py

An interactive matplotlib model of Van Schooten's parabola-drawing machine (1657), a linkage of rods and pivots that draws a parabola mechanically.

Drag the slider at the bottom to move the sliding runner E along the rail, on either side of the fixed pivot F. The parallelogram linkage, the diagonal arm through the focus ring I, and the sliding foot K all move together, and the pen point D traces the parabola.

A side panel describes each component in three ways: physically (what the part is), geometrically (what role it plays) and mathematically (its coordinates). Live values update as you move the slider. These include D's distance to the focus and to the directrix, which stay equal, the defining property of a parabola.

```bash
pip install numpy matplotlib
python3 van_schooten_machine.py
```

---

## recursivebubble.py

A recursive implementation of bubble sort. Each pass moves the largest remaining element to the end of the list, and the function then calls itself on the unsorted remainder. It stops early if a pass makes no swaps.

The function records a snapshot of the list after every swap and returns those snapshots, so you can see the sort progress step by step. Running the script sorts the example list `[1, 5, 4, 7, 3, 2, 6]` and prints each snapshot.

```bash
python3 recursivebubble.py
```

---

## csvp.py

Reads `output_prod.txt`, with one value per line, strips surrounding whitespace, and writes each value into the first column of its own row in `production_ids.csv`. No header row is added.

```bash
python3 csvp.py
```

The input and output file names are set in the script. Edit them to use different files.

---

## Licence

MIT. See [LICENSE](LICENSE).
