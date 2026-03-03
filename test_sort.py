import pytest
from sort import sort


def test_standard_normal_package():
    assert sort(10, 10, 10, 5) == "STANDARD"

def test_standard_just_under_volume_limit():
    assert sort(99, 100, 100, 19) == "STANDARD"

def test_standard_zero_dimensions_and_mass():
    assert sort(1, 1, 1, 0) == "STANDARD"


def test_special_volume_exactly_at_limit():
    assert sort(100, 100, 100, 5) == "SPECIAL"

def test_special_volume_over_limit():
    assert sort(200, 100, 100, 5) == "SPECIAL"

def test_special_single_dimension_at_limit():
    assert sort(150, 10, 10, 5) == "SPECIAL"

def test_special_single_dimension_over_limit():
    assert sort(1, 200, 1, 5) == "SPECIAL"


def test_special_mass_exactly_at_limit():
    assert sort(10, 10, 10, 20) == "SPECIAL"

def test_special_mass_over_limit():
    assert sort(10, 10, 10, 50) == "SPECIAL"


def test_rejected_bulky_by_volume_and_heavy():
    assert sort(100, 100, 100, 20) == "REJECTED"

def test_rejected_bulky_by_dimension_and_heavy():
    assert sort(150, 10, 10, 20) == "REJECTED"

def test_rejected_all_dimensions_at_limit_and_heavy():
    assert sort(150, 150, 150, 100) == "REJECTED"


def test_volume_just_over_limit():
    assert sort(100, 100, 101, 5) == "SPECIAL"

def test_dimension_just_under_limit():
    assert sort(149, 1, 1, 1) == "STANDARD"

def test_mass_just_under_limit():
    assert sort(10, 10, 10, 19) == "STANDARD"
