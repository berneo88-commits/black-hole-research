#!/usr/bin/env python3
"""Schwarzschild temperature and an idealized evaporation estimate in SI units.

The power is the Stefan–Boltzmann estimate using the horizon area. The
vacuum lifetime integrates that power with a fixed coefficient and no incoming
energy. Greybody factors and particle thresholds change the emission rate.
"""
from math import pi

G = 6.67430e-11
C = 299792458
HBAR = 1.054571817e-34
K_B = 1.380649e-23
SOLAR_MASS = 1.98892e30
YEAR = 31557600
CMB_TEMPERATURE = 2.725
TEMPERATURE_COEFFICIENT = HBAR * C**3 / (8 * pi * G * K_B)


def temperature(mass):
    return TEMPERATURE_COEFFICIENT / mass


def idealized_power(mass):
    return HBAR * C**6 / (15360 * pi * G**2 * mass**2)


def idealized_lifetime(mass):
    return 5120 * pi * G**2 * mass**3 / (HBAR * C**4)


def crossover_mass(background_temperature):
    return TEMPERATURE_COEFFICIENT / background_temperature


def mass_fraction(elapsed_fraction):
    return (1 - elapsed_fraction) ** (1 / 3)


if __name__ == "__main__":
    print(f"{'Object':<24} {'Mass (kg)':>12} {'T (K)':>12} {'Power (W)':>12} {'Lifetime (yr)':>14}")
    for name, mass in [
        ("One solar mass", SOLAR_MASS),
        ("Intermediate mass", 1e3 * SOLAR_MASS),
        ("Supermassive", 1e9 * SOLAR_MASS),
        ("Hypothetical primordial", 1e11),
    ]:
        print(
            f"{name:<24} {mass:12.3e} {temperature(mass):12.3e} "
            f"{idealized_power(mass):12.3e} {idealized_lifetime(mass) / YEAR:14.3e}"
        )

    mass = crossover_mass(CMB_TEMPERATURE)
    print(f"Present CMB crossover mass: {mass:.3e} kg ({mass / SOLAR_MASS:.3e} solar masses)")
    print(f"Solar-mass crossover temperature: {temperature(SOLAR_MASS):.3e} K")
    print(f"Present CMB temperature divided by that threshold: {CMB_TEMPERATURE / temperature(SOLAR_MASS):.3e}")
