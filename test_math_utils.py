"""
Test suite for math_utils module.
"""
import pytest
from math_utils import add, subtract, multiply, divide, is_even, factorial


class TestBasicOperations:
    """Test basic arithmetic operations."""
    
    def test_add_positive_numbers(self):
        """Test addition of positive numbers."""
        assert add(2, 3) == 5
        assert add(10, 20) == 30
    
    def test_add_negative_numbers(self):
        """Test addition with negative numbers."""
        assert add(-5, -3) == -8
        assert add(-10, 5) == -5
    
    def test_subtract_positive_numbers(self):
        """Test subtraction of positive numbers."""
        assert subtract(10, 3) == 7
        assert subtract(5, 5) == 0
    
    def test_subtract_negative_numbers(self):
        """Test subtraction with negative numbers."""
        assert subtract(5, -3) == 8
        assert subtract(-5, -3) == -2
    
    def test_multiply_positive_numbers(self):
        """Test multiplication of positive numbers."""
        assert multiply(3, 4) == 12
        assert multiply(5, 0) == 0
    
    def test_multiply_negative_numbers(self):
        """Test multiplication with negative numbers."""
        assert multiply(-3, 4) == -12
        assert multiply(-3, -4) == 12
    
    def test_divide_positive_numbers(self):
        """Test division of positive numbers."""
        assert divide(10, 2) == 5
        assert divide(9, 3) == 3
    
    def test_divide_negative_numbers(self):
        """Test division with negative numbers."""
        assert divide(-10, 2) == -5
        assert divide(10, -2) == -5
    
    def test_divide_by_zero(self):
        """Test that division by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)


class TestNumberProperties:
    """Test number property functions."""
    
    def test_is_even_positive(self):
        """Test is_even with positive numbers."""
        assert is_even(2) is True
        assert is_even(4) is True
        assert is_even(1) is False
        assert is_even(3) is False
    
    def test_is_even_negative(self):
        """Test is_even with negative numbers."""
        assert is_even(-2) is True
        assert is_even(-1) is False
    
    def test_is_even_zero(self):
        """Test is_even with zero."""
        assert is_even(0) is True


class TestFactorial:
    """Test factorial function."""
    
    def test_factorial_zero(self):
        """Test factorial of 0."""
        assert factorial(0) == 1
    
    def test_factorial_one(self):
        """Test factorial of 1."""
        assert factorial(1) == 1
    
    def test_factorial_positive(self):
        """Test factorial of positive numbers."""
        assert factorial(5) == 120
        assert factorial(3) == 6
        assert factorial(4) == 24
    
    def test_factorial_negative(self):
        """Test that factorial of negative numbers raises ValueError."""
        with pytest.raises(ValueError, match="Factorial is not defined for negative numbers"):
            factorial(-1)
