"""set_rotation() and RotationState with and without parallactic-angle tracking (see pyobs IRotation)."""

from typing import Any
from unittest.mock import AsyncMock, MagicMock

import astropy.units as u
import pytest
from astropy.coordinates import SkyCoord
from pyobs.utils.time import Time

from pyobs_gemini import GeminiFocuserRotator

LOCATION = {"longitude": 9.94, "latitude": 51.56, "elevation": 200.0}


def _gemini(rotation: float = 0.0, rotation_offset: float = 0.0) -> Any:
    gemini = GeminiFocuserRotator(location=LOCATION, rotation_offset=rotation_offset)
    gemini._driver = MagicMock()
    gemini._driver.set_rotation = AsyncMock()
    gemini._update_status = AsyncMock()  # type: ignore[method-assign]
    gemini.rotation = rotation
    return gemini


@pytest.fixture(autouse=True)
def no_wait(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pyobs_gemini.gemini.event_wait", AsyncMock())


@pytest.mark.asyncio
async def test_set_rotation_not_tracking_is_absolute() -> None:
    gemini = _gemini(rotation=10.0, rotation_offset=5.0)

    await gemini.set_rotation(42.0)

    gemini._driver.set_rotation.assert_awaited_once_with(42.0)
    assert gemini._rotation_offset == 5.0


@pytest.mark.asyncio
async def test_set_rotation_tracking_sets_offset() -> None:
    gemini = _gemini()
    gemini._skycoord = SkyCoord(120 * u.deg, 30 * u.deg, frame="icrs")
    pa = gemini.observer.parallactic_angle(Time.now(), gemini._skycoord).degree

    await gemini.set_rotation(15.0)

    assert gemini._rotation_offset == 15.0
    (target,) = gemini._driver.set_rotation.await_args.args
    assert target == pytest.approx(pa + 15.0, abs=0.1)


def test_rotation_state_tracking_reports_offset() -> None:
    gemini = _gemini(rotation=123.0, rotation_offset=7.0)
    gemini._skycoord = SkyCoord(120 * u.deg, 30 * u.deg, frame="icrs")

    state = gemini._rotation_state()

    assert state.rotation == 7.0
    assert state.position == 123.0


def test_rotation_state_not_tracking_reports_position() -> None:
    state = _gemini(rotation=123.0, rotation_offset=7.0)._rotation_state()

    assert state.rotation == 123.0
    assert state.position == 123.0
