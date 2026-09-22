import operator

import pytest

from isoduration import parse_duration


def test_equality_with_unrelated_objects():
    duration = parse_duration("P1D")
    assert duration != object()
    assert not operator.eq(duration, None)
    assert duration.__eq__(object()) is NotImplemented


def test_other_objects_can_supply_reflected_operations():
    class Other:
        def __eq__(self, other):
            return True

        def __radd__(self, other):
            return "added"

        def __rsub__(self, other):
            return "subtracted"

    duration = parse_duration("P1D")
    other = Other()
    assert duration == other
    assert duration + other == "added"
    assert duration - other == "subtracted"


@pytest.mark.parametrize("operation", [operator.add, operator.sub])
@pytest.mark.parametrize("reverse", [False, True])
def test_unsupported_arithmetic_raises_type_error(operation, reverse):
    operands = (parse_duration("P1D"), object())
    if reverse:
        operands = operands[::-1]
    with pytest.raises(TypeError):
        operation(*operands)
