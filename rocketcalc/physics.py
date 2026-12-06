"""Rocket and orbital mechanics formulas (SI units)."""
from __future__ import annotations

import math
from dataclasses import dataclass

G0 = 9.80665  # standard gravity, m/s²

BODIES = {  # gravitational parameter mu (m³/s²), radius (m)
    "earth": (3.986004418e14, 6_371_000),
    "moon": (4.9048695e12, 1_737_400),
    "mars": (4.282837e13, 3_389_500),
}
SUN_MU = 1.32712440018e20
AU = 1.495978707e11


def delta_v(isp_s: float, m0: float, mf: float) -> float:
    """Tsiolkovsky rocket equation: Δv = Isp·g0·ln(m0/mf)."""
    if m0 <= mf or mf <= 0:
        raise ValueError("initial mass must be greater than final mass > 0")
    return isp_s * G0 * math.log(m0 / mf)


def propellant_for(dv: float, isp_s: float, mf: float) -> float:
    """Propellant mass needed to give dry+payload mass `mf` a delta-v of `dv`."""
    return mf * (math.exp(dv / (isp_s * G0)) - 1)


@dataclass
class Stage:
    name: str
    dry_kg: float
    prop_kg: float
    isp_s: float
    thrust_n: float = 0.0


def stack_delta_v(stages: list[Stage], payload_kg: float) -> list[tuple[str, float, float]]:
    """Return [(stage, Δv m/s, liftoff TWR)] for stages fired bottom-up."""
    out = []
    for i, s in enumerate(stages):
        upper = sum(x.dry_kg + x.prop_kg for x in stages[i + 1:]) + payload_kg
        m0 = s.dry_kg + s.prop_kg + upper
        mf = s.dry_kg + upper
        twr = s.thrust_n / (m0 * G0) if s.thrust_n else 0.0
        out.append((s.name, delta_v(s.isp_s, m0, mf), twr))
    return out


def circular_velocity(mu: float, r: float) -> float:
    return math.sqrt(mu / r)


def escape_velocity(mu: float, r: float) -> float:
    return math.sqrt(2 * mu / r)


def orbital_period(mu: float, a: float) -> float:
    return 2 * math.pi * math.sqrt(a ** 3 / mu)


def hohmann(mu: float, r1: float, r2: float) -> tuple[float, float, float]:
    """Two-burn Hohmann transfer between circular orbits. Returns (dv1, dv2, transfer_time_s)."""
    a = (r1 + r2) / 2
    dv1 = abs(math.sqrt(mu / r1) * (math.sqrt(2 * r2 / (r1 + r2)) - 1))
    dv2 = abs(math.sqrt(mu / r2) * (1 - math.sqrt(2 * r1 / (r1 + r2))))
    return dv1, dv2, math.pi * math.sqrt(a ** 3 / mu)


def synodic_period_days(p1_days: float, p2_days: float) -> float:
    """How often a launch window repeats (e.g. Earth–Mars ≈ 780 days)."""
    return 1 / abs(1 / p1_days - 1 / p2_days)


# Rough public figures, for education only
FALCON9_APPROX = [
    Stage("Falcon 9 booster", 25_600, 395_700, 296, 7_607_000),
    Stage("Falcon 9 upper", 3_900, 92_670, 348, 981_000),
]
