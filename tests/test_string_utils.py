"""
Tests for StringUtils class
"""

import pytest
from string_utils import StringUtils


class TestStringUtils:
    """Test suite for StringUtils class."""
    
    def test_reverse(self):
        """Test string reversal."""
        assert StringUtils.reverse("hello") == "olleh"
        assert StringUtils.reverse("") == ""
        assert StringUtils.reverse("a") == "a"
        assert StringUtils.reverse("12345") == "54321"
    
    def test_to_title_case(self):
        """Test title case conversion."""
        assert StringUtils.to_title_case("hello world") == "Hello World"
        assert StringUtils.to_title_case("HELLO WORLD") == "Hello World"
        assert StringUtils.to_title_case("hello") == "Hello"
        assert StringUtils.to_title_case("") == ""
    
    def test_remove_whitespace(self):
        """Test whitespace removal."""
        assert StringUtils.remove_whitespace("hello world") == "helloworld"
        assert StringUtils.remove_whitespace("  hello  ") == "hello"
        assert StringUtils.remove_whitespace("h e l l o") == "hello"
        assert StringUtils.remove_whitespace("") == ""
    
    def test_truncate(self):
        """Test string truncation."""
        assert StringUtils.truncate("hello world", 5) == "he..."
        assert StringUtils.truncate("hello", 10) == "hello"
        assert StringUtils.truncate("hello world", 8, "..") == "hello .."
        assert StringUtils.truncate("test", 4) == "test"
        assert StringUtils.truncate("", 5) == ""
    
    def test_is_palindrome(self):
        """Test palindrome detection."""
        assert StringUtils.is_palindrome("racecar") == True
        assert StringUtils.is_palindrome("hello") == False
        assert StringUtils.is_palindrome("A man a plan a canal Panama") == True
        assert StringUtils.is_palindrome("Racecar", case_sensitive=False) == True
        assert StringUtils.is_palindrome("Racecar", case_sensitive=True) == False
        assert StringUtils.is_palindrome("") == True
    
    def test_count_words(self):
        """Test word counting."""
        assert StringUtils.count_words("hello world") == 2
        assert StringUtils.count_words("one") == 1
        assert StringUtils.count_words("") == 0
        assert StringUtils.count_words("the quick brown fox") == 4
        assert StringUtils.count_words("  multiple   spaces  ") == 2
    
    def test_capitalize_words(self):
        """Test word capitalization."""
        assert StringUtils.capitalize_words("hello world") == "Hello World"
        assert StringUtils.capitalize_words("HELLO WORLD") == "Hello World"
        assert StringUtils.capitalize_words("hello") == "Hello"
        assert StringUtils.capitalize_words("") == ""
    
    def test_snake_to_camel(self):
        """Test snake_case to camelCase conversion."""
        assert StringUtils.snake_to_camel("hello_world") == "helloWorld"
        assert StringUtils.snake_to_camel("my_variable_name") == "myVariableName"
        assert StringUtils.snake_to_camel("test") == "test"
        assert StringUtils.snake_to_camel("one_two_three_four") == "oneTwoThreeFour"
    
    def test_camel_to_snake(self):
        """Test camelCase to snake_case conversion."""
        assert StringUtils.camel_to_snake("helloWorld") == "hello_world"
        assert StringUtils.camel_to_snake("myVariableName") == "my_variable_name"
        assert StringUtils.camel_to_snake("test") == "test"
        assert StringUtils.camel_to_snake("oneTwoThreeFour") == "one_two_three_four"
    
    def test_remove_duplicates_preserve_order(self):
        """Test duplicate removal with order preservation."""
        assert StringUtils.remove_duplicates("hello") == "helo"
        assert StringUtils.remove_duplicates("aabbcc") == "abc"
        assert StringUtils.remove_duplicates("abcabc") == "abc"
        assert StringUtils.remove_duplicates("") == ""
        assert StringUtils.remove_duplicates("a") == "a"
    
    def test_remove_duplicates_no_order(self):
        """Test duplicate removal without order preservation."""
        result = StringUtils.remove_duplicates("hello", preserve_order=False)
        assert len(result) == 4
        assert set(result) == set("helo")


# Edge case tests
class TestStringUtilsEdgeCases:
    """Test edge cases for StringUtils."""
    
    def test_empty_strings(self):
        """Test all methods with empty strings."""
        assert StringUtils.reverse("") == ""
        assert StringUtils.to_title_case("") == ""
        assert StringUtils.remove_whitespace("") == ""
        assert StringUtils.truncate("", 5) == ""
        assert StringUtils.is_palindrome("") == True
        assert StringUtils.count_words("") == 0
        assert StringUtils.capitalize_words("") == ""
    
    def test_single_character(self):
        """Test methods with single character strings."""
        assert StringUtils.reverse("a") == "a"
        assert StringUtils.is_palindrome("a") == True
        assert StringUtils.count_words("a") == 1
        assert StringUtils.remove_duplicates("a") == "a"
    
    def test_special_characters(self):
        """Test methods with special characters."""
        assert StringUtils.reverse("!@#$") == "$#@!"
        assert StringUtils.remove_whitespace("! @ # $") == "!@#$"
        assert StringUtils.count_words("hello, world!") == 2