"""
Basic test examples demonstrating pytest features.
"""
import pytest


def test_simple_assertion():
    """Simple test with basic assertion."""
    assert 1 + 1 == 2
    assert "hello" == "hello"


def test_list_operations():
    """Test list operations."""
    my_list = [1, 2, 3]
    assert len(my_list) == 3
    assert 2 in my_list
    assert my_list[0] == 1


def test_dictionary_operations():
    """Test dictionary operations."""
    my_dict = {"name": "Alice", "age": 30}
    assert my_dict["name"] == "Alice"
    assert "age" in my_dict
    assert my_dict.get("city") is None


@pytest.mark.parametrize("input_value,expected", [
    (2, 4),
    (3, 9),
    (4, 16),
    (5, 25),
])
def test_square_function(input_value, expected):
    """Parametrized test for squaring numbers."""
    assert input_value ** 2 == expected


@pytest.fixture
def sample_data():
    """Fixture providing sample data for tests."""
    return {"numbers": [1, 2, 3, 4, 5], "sum": 15}


def test_with_fixture(sample_data):
    """Test using a fixture."""
    assert sum(sample_data["numbers"]) == sample_data["sum"]
    assert len(sample_data["numbers"]) == 5
