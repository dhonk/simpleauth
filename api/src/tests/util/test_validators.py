import pytest

import src.util.validators as v


def test_valid_email():
    assert v.email("ddanielhongg@gmail.com")


def test_invalid_email():
    with pytest.raises(ValueError):
        v.email("abcdefg")


def test_valid_username():
    assert v.username("d_honk")


def test_invalid_username():
    with pytest.raises(ValueError):
        v.username("!!??@@")


def test_valid_password():
    assert v.password("BaLLa1234%")


def test_invalid_password():
    with pytest.raises(ValueError):
        v.password("")
