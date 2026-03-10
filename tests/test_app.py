import pytest
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from app import normalize_name


def test_normalize_name_trims_and_collapses_spaces():
    assert normalize_name(" Ana Maria ") == "Ana Maria"


def test_normalize_name_with_single_word():
    assert normalize_name("João") == "João"


def test_normalize_name_raises_error_for_empty_string():
    with pytest.raises(ValueError):
        normalize_name(" ")

    with pytest.raises(ValueError):
        normalize_name("")


def test_normalize_name_raises_error_for_non_string_input():
    with pytest.raises(TypeError):
        normalize_name(None)

    with pytest.raises(TypeError):
        normalize_name(123)