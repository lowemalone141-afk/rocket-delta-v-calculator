# rocket-delta-v-calculator

A command-line **rocket science calculator**: the Tsiolkovsky rocket equation, multi-stage Δv with thrust-to-weight, Hohmann transfers, orbital velocity and period, escape velocity, and Earth→Mars launch windows. Pure Python, no dependencies, every formula unit tested against known values.

## Features

- `dv`: Δv from Isp and wet/dry mass
- `stack`: stage-by-stage Δv and liftoff TWR (ships with an approximate Falcon 9 model)
- `hohmann`: two-burn transfer Δv and coast time around Earth, the Moon or Mars
- `orbit`: circular velocity, escape velocity and period at any altitude
- `window`: Earth→Mars Hohmann transfer time and how often windows open (synodic period)
- A library you can import: `from rocketcalc.physics import delta_v, hohmann`

## Quick start

```bash
git clone https://github.com/lowemalone141-afk/rocket-delta-v-calculator
cd rocket-delta-v-calculator
python -m rocketcalc dv --isp 348 --m0 96570 --mf 3900
python -m rocketcalc stack falcon9 --payload 15000
python -m rocketcalc hohmann --from-alt 400 --to-alt 35786
python -m rocketcalc orbit --body mars --alt 300
python -m rocketcalc window
```

## Example output

```text
Falcon 9 booster   Δv   3,939 m/s   TWR 1.46
Falcon 9 upper     Δv   6,059 m/s   TWR 0.90
Total              Δv   9,998 m/s  (≈9,400 m/s needed for LEO incl. losses)

burn 1: 2,399 m/s  burn 2: 1,457 m/s  total: 3,857 m/s  coast: 5.29 h
Earth→Mars Hohmann: 259 days, heliocentric Δv 2,946 + 2,650 m/s; windows every 780 days
```

> The Falcon 9 numbers are rough public estimates for learning, not official data. The stack model ignores gravity and drag losses and the booster's landing propellant reserve.

## The formulas

| Quantity | Formula |
|---|---|
| Rocket equation | Δv = Isp · g₀ · ln(m₀ / m_f) |
| Circular velocity | v = √(μ / r) |
| Escape velocity | v = √(2μ / r) |
| Period | T = 2π √(a³ / μ) |
| Synodic period | 1 / \|1/P₁ − 1/P₂\| |

No API keys or environment variables are needed.

## Tests

```bash
pip install -r requirements.txt
pytest
```

## Roadmap

- [ ] Gravity and drag loss estimates
- [ ] Starship presets and propellant refilling scenarios
- [ ] Plane-change and bi-elliptic transfers
- [ ] Porkchop plot for Mars windows

## License

MIT © 2026 Lowe Malone
