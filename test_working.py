import pytest
from working import convert

def main():
    test_rang()
    test_value()
    test_form()

def test_rang():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9:00 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("12 AM to 12 PM") == "00:00 to 12:00"

def test_value():
    with pytest.raises(ValueError):
        convert("9 AM - 5 PM")

def test_form():
    with pytest.raises(ValueError):
        convert("9:60 AM to 5 PM")
        convert("9 AM to 13 PM")
        convert("9:00 AM to 5:60 PM")

if __name__ == "__main__":
    main()
