"""
String Utility Wrapper
A collection of common string manipulation functions.
"""


class StringUtils:
    """Utility class for common string operations."""
    
    @staticmethod
    def reverse(text: str) -> str:
        """Reverse a string.
        
        Args:
            text: The string to reverse
            
        Returns:
            The reversed string
        """
        return text[::-1]
    
    @staticmethod
    def to_title_case(text: str) -> str:
        """Convert string to title case.
        
        Args:
            text: The string to convert
            
        Returns:
            String in title case
        """
        return text.title()
    
    @staticmethod
    def remove_whitespace(text: str) -> str:
        """Remove all whitespace from a string.
        
        Args:
            text: The string to process
            
        Returns:
            String with all whitespace removed
        """
        return ''.join(text.split())
    
    @staticmethod
    def truncate(text: str, max_length: int, suffix: str = "...") -> str:
        """Truncate a string to a maximum length with optional suffix.
        
        Args:
            text: The string to truncate
            max_length: Maximum length of the result
            suffix: Suffix to append if truncated (default: "...")
            
        Returns:
            Truncated string
        """
        if len(text) <= max_length:
            return text
        return text[:max_length - len(suffix)] + suffix
    
    @staticmethod
    def is_palindrome(text: str, case_sensitive: bool = False) -> bool:
        """Check if a string is a palindrome.
        
        Args:
            text: The string to check
            case_sensitive: Whether to consider case (default: False)
            
        Returns:
            True if palindrome, False otherwise
        """
        if not case_sensitive:
            text = text.lower()
        # Remove non-alphanumeric characters
        cleaned = ''.join(c for c in text if c.isalnum())
        return cleaned == cleaned[::-1]
    
    @staticmethod
    def count_words(text: str) -> int:
        """Count the number of words in a string.
        
        Args:
            text: The string to count words in
            
        Returns:
            Number of words
        """
        return len(text.split())
    
    @staticmethod
    def capitalize_words(text: str) -> str:
        """Capitalize the first letter of each word.
        
        Args:
            text: The string to capitalize
            
        Returns:
            String with each word capitalized
        """
        return ' '.join(word.capitalize() for word in text.split())
    
    @staticmethod
    def snake_to_camel(text: str) -> str:
        """Convert snake_case to camelCase.
        
        Args:
            text: The snake_case string
            
        Returns:
            camelCase string
        """
        components = text.split('_')
        return components[0] + ''.join(x.title() for x in components[1:])
    
    @staticmethod
    def camel_to_snake(text: str) -> str:
        """Convert camelCase to snake_case.
        
        Args:
            text: The camelCase string
            
        Returns:
            snake_case string
        """
        result = []
        for i, char in enumerate(text):
            if char.isupper() and i > 0:
                result.append('_')
            result.append(char.lower())
        return ''.join(result)
    
    @staticmethod
    def remove_duplicates(text: str, preserve_order: bool = True) -> str:
        """Remove duplicate characters from a string.
        
        Args:
            text: The string to process
            preserve_order: Whether to preserve character order (default: True)
            
        Returns:
            String with duplicates removed
        """
        if preserve_order:
            seen = set()
            result = []
            for char in text:
                if char not in seen:
                    seen.add(char)
                    result.append(char)
            return ''.join(result)
        else:
            return ''.join(set(text))
