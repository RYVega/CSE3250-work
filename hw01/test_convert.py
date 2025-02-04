'''
Simple pytest unit tests for basic execution, edge cases, and unexpected inputs
'''
import pytest
from convert import convert

@pytest.mark.parametrize("input_value, expected_output", [
    #basic tests for all of them. 3 for each conversion
    ("1 lbs", "0.45 kg"),
    ("5 lbs", "2.27 kg"),
    ("13 lbs", "5.90 kg"),
    ("1 kg", "2.20 lbs"),
    ("5 kg", "11.02 lbs"),
    ("13 kg", "28.66 lbs"),
    ("100 F", "37.78 C"),
    ("50 F", "10.00 C"),
    ("25 F", "-3.89 C"),
    ("1 C", "33.80 F"),
    ("5 C", "41.00 F"),
    ("22 C", "71.60 F"),
    ("1 ft", "0.30 m"),
    ("5 ft", "1.52 m"),
    ("12 ft", "3.66 m"),
    ("1 m", "3.28 ft"),
    ("5 m", "16.40 ft"),
    ("12 m", "39.37 ft"),
    ("1 ac", "43560.00 sqft"),
    ("5 ac", "217800.00 sqft"),
    ("7 ac", "304920.00 sqft"),
    ("1000 sqft", "0.02 ac"),
    ("10000 sqft", "0.23 ac"),
    ("50000 sqft", "1.15 ac"),

    # 1 edge cases for each conversion
    ("0 lbs", "0.00 kg"),
    ("0 kg", "0.00 lbs"),
    ("0 F", "-17.78 C"),
    ("0 C", "32.00 F"),
    ("0 ft", "0.00 m"),
    ("0 m", "0.00 ft"),
    ("0 ac", "0.00 sqft"),
    ("0 sqft", "0.00 ac")


])
def test_convert(input_value, expected_output):
    '''
    tests for all of the basic tests along with the edge cases
    '''
    assert convert(input_value) == expected_output

def test_invalid_input():
    '''
    testing when just putting the unit of measure
    '''
    result = convert("lbs")
    assert result == "invalid input"

def test_invalid_inputa():
    '''
    testing for random string input
    '''
    result = convert("12312bkdbjae kg")
    assert result == "invalid input"

def test_invalid_inputb():
    '''
    testing when input is just a space
    '''
    result = convert(" ")
    assert result == "invalid input"

def test_invalid_inputc():
    '''
    testing when there are no numbers
    '''
    result = convert("csdjcnsidc m")
    assert result == "invalid input"

def test_invalid_inputd():
    '''
    testing for 2 gibberish words
    '''
    result = convert("ndjks ddnjed")
    assert result == "invalid input"

def test_invalid_inpute():
    '''
    testing when both are numbers
    '''
    result = convert("43 435")
    assert result == "invalid input"

def test_invalid_inputf():
    '''
    testing when the unit is put twice
    '''
    result = convert("ac ac")
    assert result == "invalid input"

def test_invalid_inputg():
    '''
    testing when the unit and the value are swapped
    '''
    result = convert("sqft 20")
    assert result == "invalid input"
