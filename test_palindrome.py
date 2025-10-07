from palindrome import is_palindrome
import pytest

def test_is_even_palindrome():
    word = "hannah"

    assert is_palindrome(word)

def test_is_odd_palindrome():
    word = "racecar"

    assert is_palindrome(word)

def test_not_palindrome():
    word = "annah"

    assert not is_palindrome(word)

def test_is_number_palindrome():
    word = "123454321"

    assert is_palindrome(word)

def test_is_not_number_palindrome():
    word = "12345432"

    assert not is_palindrome(word)

# Replace this comment with your tests of is_palindrome.