"""
Test suite for string utility functions.
"""
import pytest


def reverse_string(s):
    """Reverse a string."""
    return s[::-1]


def count_vowels(s):
    """Count the number of vowels in a string."""
    vowels = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)


def is_palindrome(s):
    """Check if a string is a palindrome."""
    s = s.lower().replace(" ", "")
    return s == s[::-1]


class TestStringOperations:
    """Test string manipulation functions."""
    
    def test_reverse_string(self):
        """Test string reversal."""
        assert reverse_string("hello") == "olleh"
        assert reverse_string("Python") == "nohtyP"
        assert reverse_string("") == ""
        assert reverse_string("a") == "a"
    
    def test_count_vowels(self):
        """Test vowel counting."""
        assert count_vowels("hello") == 2
        assert count_vowels("Python") == 1
        assert count_vowels("AEIOU") == 5
        assert count_vowels("bcdfg") == 0
        assert count_vowels("") == 0
    
    def test_is_palindrome(self):
        """Test palindrome detection."""
        assert is_palindrome("racecar") is True
        assert is_palindrome("A man a plan a canal Panama") is True
        assert is_palindrome("hello") is False
        assert is_palindrome("") is True
        assert is_palindrome("a") is True
