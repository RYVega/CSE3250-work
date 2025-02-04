import pytest
from convert import convert

@pytest.mark.parametrize("input_value, expected_output", [
    ("1 lbs", "0.45 kg"),
])
def test_convert(input_value, expected_output):
    assert convert(input_value) == expected_output