import pytest

from isoduration import parse_duration
from isoduration.parser.exceptions import UnparseableValue


@pytest.mark.parametrize(
    "text",
    [
        "PT000022.22",
        "P1",
        "-P1",
        "+P1",
        "PT1",
        "P1Y2",
        "P1MT1",
        "PT1H2",
        "P1Y2T3H",
        "P1.5",
        "PT0.5",
        "P1Y2.5T3H",
    ],
)
def test_numeric_components_require_designators(text):
    with pytest.raises(UnparseableValue):
        parse_duration(text)


@pytest.mark.parametrize("text", ["P0D", "PT0S", "P1Y2DT3H", "-P1DT2.5S"])
def test_complete_components_still_parse(text):
    assert str(parse_duration(text)) == ("P0D" if text == "PT0S" else text)
