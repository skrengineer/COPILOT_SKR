# String Utils Project

A simple Python project providing a string utility wrapper with common string manipulation functions.

## Features

The `StringUtils` class provides the following methods:

- **reverse()** - Reverse a string
- **to_title_case()** - Convert string to title case
- **remove_whitespace()** - Remove all whitespace from a string
- **truncate()** - Truncate a string to a maximum length
- **is_palindrome()** - Check if a string is a palindrome
- **count_words()** - Count the number of words
- **capitalize_words()** - Capitalize the first letter of each word
- **snake_to_camel()** - Convert snake_case to camelCase
- **camel_to_snake()** - Convert camelCase to snake_case
- **remove_duplicates()** - Remove duplicate characters

## Usage

```python
from string_utils import StringUtils

# Reverse a string
result = StringUtils.reverse("Hello")
print(result)  # "olleH"

# Convert to title case
result = StringUtils.to_title_case("hello world")
print(result)  # "Hello World"

# Check palindrome
result = StringUtils.is_palindrome("racecar")
print(result)  # True
```

## Running the Demo

Run the example file to see all utilities in action:

```bash
python main.py
```

## Requirements

- Python 3.6+
