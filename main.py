"""
Example usage of StringUtils
"""

from string_utils import StringUtils


def main():
    # Example usage of string utilities
    utils = StringUtils()
    
    print("=== String Utils Demo ===\n")
    
    # Reverse
    text = "Hello, World!"
    print(f"Original: {text}")
    print(f"Reversed: {utils.reverse(text)}\n")
    
    # Title case
    text2 = "hello world from python"
    print(f"Original: {text2}")
    print(f"Title Case: {utils.to_title_case(text2)}\n")
    
    # Remove whitespace
    text3 = "  Hello   World  "
    print(f"Original: '{text3}'")
    print(f"No Whitespace: '{utils.remove_whitespace(text3)}'\n")
    
    # Truncate
    text4 = "This is a very long string that needs truncation"
    print(f"Original: {text4}")
    print(f"Truncated: {utils.truncate(text4, 20)}\n")
    
    # Palindrome check
    text5 = "racecar"
    print(f"Is '{text5}' a palindrome? {utils.is_palindrome(text5)}")
    text6 = "hello"
    print(f"Is '{text6}' a palindrome? {utils.is_palindrome(text6)}\n")
    
    # Word count
    text7 = "The quick brown fox jumps"
    print(f"Text: {text7}")
    print(f"Word count: {utils.count_words(text7)}\n")
    
    # Case conversion
    snake = "hello_world_example"
    print(f"Snake case: {snake}")
    print(f"To camel: {utils.snake_to_camel(snake)}\n")
    
    camel = "helloWorldExample"
    print(f"Camel case: {camel}")
    print(f"To snake: {utils.camel_to_snake(camel)}\n")
    
    # Remove duplicates
    text8 = "programming"
    print(f"Original: {text8}")
    print(f"No duplicates: {utils.remove_duplicates(text8)}")


if __name__ == "__main__":
    main()
