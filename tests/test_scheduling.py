import pytest

from app.services.scheduling import build_prep_schedule


@pytest.mark.parametrize(
    "line_preps, expected",
    [
        ([180], [(1, 180), (2, 0)]),
        ([180, 75], [(1, 180), (2, 75)]),
        ([60, 180], [(2, 180), (1, 60)]),            # sorted by load, not id
        ([100, 100], [(1, 100), (2, 100)]),          # tie keeps id order
        ([90, 60, 75, 45], [(1, 135), (2, 135)]),
        ([50, 200, 60, 10], [(2, 200), (1, 120)]),   # greedy, request order
    ],
)
def test_build_prep_schedule(line_preps, expected):
    assert build_prep_schedule(line_preps) == expected
