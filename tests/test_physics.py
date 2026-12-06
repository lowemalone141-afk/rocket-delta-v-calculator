import math

import pytest

from rocketcalc.__main__ import main
from rocketcalc.physics import (AU, BODIES, FALCON9_APPROX, SUN_MU, G0, circular_velocity, delta_v, escape_velocity,
                                hohmann, orbital_period, propellant_for, stack_delta_v, synodic_period_days)

MU, R = BODIES["earth"]


def test_delta_v_basic():
    assert delta_v(300, math.e, 1) == pytest.approx(300 * G0)
    with pytest.raises(ValueError):
        delta_v(300, 1, 2)


def test_propellant_inverse():
    prop = propellant_for(3000, 350, 1000)
    assert delta_v(350, 1000 + prop, 1000) == pytest.approx(3000)


def test_leo_velocity_and_period():
    r = R + 400_000
    assert circular_velocity(MU, r) == pytest.approx(7_670, rel=0.01)
    assert orbital_period(MU, r) / 60 == pytest.approx(92.6, rel=0.01)
    assert escape_velocity(MU, R) == pytest.approx(11_186, rel=0.01)


def test_hohmann_leo_to_geo():
    dv1, dv2, t = hohmann(MU, R + 200_000, 42_164_000)
    assert dv1 + dv2 == pytest.approx(3_900, rel=0.03)
    assert t / 3600 == pytest.approx(5.3, rel=0.05)


def test_mars_transfer_and_window():
    _, _, t = hohmann(SUN_MU, AU, 1.524 * AU)
    assert t / 86400 == pytest.approx(259, rel=0.02)
    assert synodic_period_days(365.25, 686.98) == pytest.approx(780, rel=0.01)


def test_falcon9_stack_is_plausible():
    res = stack_delta_v(FALCON9_APPROX, 15_000)
    total = sum(dv for _, dv, _ in res)
    assert 8_000 < total < 11_000
    assert res[0][2] > 1.0  # can lift off


def test_cli(capsys):
    assert main(["orbit", "--alt", "400"]) == 0
    assert "period" in capsys.readouterr().out
