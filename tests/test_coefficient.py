import pytest

from maimai_py.enums import FCType
from maimai_py.utils import ScoreCoefficient


@pytest.mark.parametrize(
    ("achievements", "fc", "expected"),
    [
        (100.5, None, 315),
        (100.5, FCType.FC, 315),
        (100.5, FCType.FCP, 315),
        (100.5, FCType.AP, 316),
        (101.0, FCType.APP, 316),
    ],
)
def test_sssp_ap_rating_bonus(achievements, fc, expected):
    assert ScoreCoefficient(achievements, fc).ra(14.0) == expected


def test_ap_rating_bonus_is_capped_to_sssp():
    assert ScoreCoefficient(100.0, FCType.AP).ra(14.0) == 302
