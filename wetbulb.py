#!/usr/bin/env python3
"""
Wet bulb temperature calculator.

Uses Stull's (2011) empirical approximation:
    Tw = T*atan(0.151977*sqrt(RH + 8.313659))
         + atan(T + RH) - atan(RH - 1.676331)
         + 0.00391838*RH**1.5*atan(0.023101*RH)
         - 4.686035

Valid roughly for RH 5-99% and T -20C to 50C at sea level pressure.

Usage:
    python3 wetbulb.py                  # interactive prompts
    python3 wetbulb.py 38 40            # temp_C humidity_pct as args
    python3 wetbulb.py --f 100 40       # pass temp in Fahrenheit
"""

import sys
import math
import argparse


def wet_bulb_c(temp_c: float, rh_pct: float) -> float:
    """Return wet bulb temperature in Celsius given dry bulb temp (C) and RH (%)."""
    T = temp_c
    RH = rh_pct

    term1 = T * math.atan(0.151977 * math.sqrt(RH + 8.313659))
    term2 = math.atan(T + RH)
    term3 = math.atan(RH - 1.676331)
    term4 = 0.00391838 * (RH ** 1.5) * math.atan(0.023101 * RH)

    tw_rad_terms = term1 + term2 - term3 + term4 - 4.686035
    return tw_rad_terms


def c_to_f(c: float) -> float:
    return c * 9 / 5 + 32


def f_to_c(f: float) -> float:
    return (f - 32) * 5 / 9


def danger_note(tw_c: float) -> str:
    if tw_c >= 35:
        return "EXTREME: theoretical survival limit. Fatal within hours even at rest, in shade."
    elif tw_c >= 30.6:
        return "SEVERE: real-world critical limit per Vecellio et al. research. Dangerous for healthy adults."
    elif tw_c >= 28:
        return "HIGH: serious risk for vulnerable groups (elderly, ill, exertion)."
    elif tw_c >= 24:
        return "MODERATE: caution advised for outdoor exertion and vulnerable groups."
    else:
        return "LOW: limited heat stress risk under these conditions."


def run(temp: float, rh: float, in_fahrenheit: bool) -> None:
    if not (0 <= rh <= 100):
        sys.exit("Error: relative humidity must be between 0 and 100.")

    temp_c = f_to_c(temp) if in_fahrenheit else temp
    tw_c = wet_bulb_c(temp_c, rh)
    tw_f = c_to_f(tw_c)

    unit_label = "°F" if in_fahrenheit else "°C"
    input_temp_display = temp

    print(f"\nInput:  {input_temp_display}{unit_label} dry bulb, {rh}% relative humidity")
    print(f"Wet bulb temperature: {tw_c:.1f}°C  ({tw_f:.1f}°F)")
    print(f"Risk level: {danger_note(tw_c)}\n")


def main():
    parser = argparse.ArgumentParser(description="Calculate wet bulb temperature from dry bulb temp and humidity.")
    parser.add_argument("temp", nargs="?", type=float, help="Dry bulb (air) temperature")
    parser.add_argument("humidity", nargs="?", type=float, help="Relative humidity (%%)")
    parser.add_argument("--f", action="store_true", help="Treat input temperature as Fahrenheit (default is Celsius)")
    args = parser.parse_args()

    if args.temp is None or args.humidity is None:
        unit = "Fahrenheit" if args.f else "Celsius"
        try:
            temp = float(input(f"Highest Dry bulb temperature ({unit}): ").strip())
            rh = float(input("Relative humidity (%): ").strip())
        except ValueError:
            sys.exit("Error: please enter numeric values.")
    else:
        temp = args.temp
        rh = args.humidity

    run(temp, rh, args.f)


if __name__ == "__main__":
    main()