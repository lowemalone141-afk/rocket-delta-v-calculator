"""CLI examples:
  python -m rocketcalc dv --isp 348 --m0 96570 --mf 3900
  python -m rocketcalc stack falcon9 --payload 15000
  python -m rocketcalc hohmann --from-alt 400 --to-alt 35786
  python -m rocketcalc orbit --body mars --alt 300
  python -m rocketcalc window
"""
from __future__ import annotations

import argparse

from .physics import (AU, BODIES, FALCON9_APPROX, SUN_MU, circular_velocity, delta_v, escape_velocity, hohmann,
                      orbital_period, stack_delta_v, synodic_period_days)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="rocketcalc", description="Rocket & orbital mechanics calculator")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("dv", help="Tsiolkovsky Δv"); s.add_argument("--isp", type=float, required=True)
    s.add_argument("--m0", type=float, required=True); s.add_argument("--mf", type=float, required=True)
    s = sub.add_parser("stack", help="multi-stage Δv"); s.add_argument("rocket", choices=["falcon9"])
    s.add_argument("--payload", type=float, default=0)
    s = sub.add_parser("hohmann", help="transfer between circular orbits")
    s.add_argument("--body", default="earth", choices=list(BODIES))
    s.add_argument("--from-alt", type=float, required=True, help="km"); s.add_argument("--to-alt", type=float, required=True, help="km")
    s = sub.add_parser("orbit", help="circular orbit facts"); s.add_argument("--body", default="earth", choices=list(BODIES))
    s.add_argument("--alt", type=float, required=True, help="km")
    sub.add_parser("window", help="Earth→Mars transfer window facts")
    a = p.parse_args(argv)

    if a.cmd == "dv":
        print(f"Δv = {delta_v(a.isp, a.m0, a.mf):,.0f} m/s")
    elif a.cmd == "stack":
        total = 0.0
        for name, dv, twr in stack_delta_v(FALCON9_APPROX, a.payload):
            total += dv
            print(f"{name:<18} Δv {dv:>7,.0f} m/s   TWR {twr:.2f}")
        print(f"{'Total':<18} Δv {total:>7,.0f} m/s  (≈9,400 m/s needed for LEO incl. losses)")
    elif a.cmd in ("hohmann", "orbit"):
        mu, R = BODIES[a.body]
        if a.cmd == "hohmann":
            dv1, dv2, t = hohmann(mu, R + a.from_alt * 1000, R + a.to_alt * 1000)
            print(f"burn 1: {dv1:,.0f} m/s  burn 2: {dv2:,.0f} m/s  total: {dv1 + dv2:,.0f} m/s  "
                  f"coast: {t / 3600:.2f} h")
        else:
            r = R + a.alt * 1000
            print(f"{a.body} {a.alt:.0f} km: v = {circular_velocity(mu, r):,.0f} m/s, "
                  f"escape = {escape_velocity(mu, r):,.0f} m/s, period = {orbital_period(mu, r) / 60:.1f} min")
    else:
        dv1, dv2, t = hohmann(SUN_MU, 1.0 * AU, 1.524 * AU)
        print(f"Earth→Mars Hohmann: {t / 86400:.0f} days, heliocentric Δv {dv1:,.0f} + {dv2:,.0f} m/s; "
              f"windows every {synodic_period_days(365.25, 686.98):.0f} days")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
