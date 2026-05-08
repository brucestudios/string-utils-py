\"\"\"String utility functions.\"\"\"

import string
from typing import List


def reverse_string(s: str) -> str:
    """Return the reversed string."""
    return s[::-1]


def capitalize_words(s: str) -> str:
    """Return the string with each word capitalized."""
    return ' '.join(word.capitalize() for word in s.split())


def remove_punctuation(s: str) -> str:
    """Return the string with all punctuation removed."""
    return s.translate(str.maketrans('', '', string.punctuation))


def count_words(s: str) -> int:
    """Return the number of words in the string."""
    return len(s.split())


def is_palindrome(s: str) -> bool:
    """Check if the string is a palindrome (ignoring case and non-alphanumeric)."""
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]


def to_snake_case(s: str) -> str:
    """Convert a string to snake_case."""
    # Replace hyphens and spaces with underscores, then insert underscores before capitals
    s = s.replace('-', ' ').replace('_', ' ')
    # Insert underscore before uppercase letters (except first)
    result = []
    for i, ch in enumerate(s):
        if ch.isupper() and i != 0:
            result.append('_')
        result.append(ch)
    # Join, lower, and replace spaces with underscores
    return ''.join(result).lower().replace(' ', '_')


def to_camel_case(s: str) -> str:
    """Convert a string to camelCase."""
    # Split by spaces, underscores, hyphens
    words = s.replace('_', ' ').replace('-', ' ').split()
    if not words:
        return ''
    # First word lowercased, rest capitalized
    return words[0].lower() + ''.join(word.capitalize() for word in words[1:])


def truncate(s: str, length: int, suffix: str = '...') -> str:
    """Truncate string to given length, adding suffix if truncated."""
    if len(s) <= length:
        return s
    return s[:length - len(suffix)] + suffix


__all__ = [
    'reverse_string',
    'capitalize_words',
    'remove_punctuation',
    'count_words',
    'is_palindrome',
    'to_snake_case',
    'to_camel_case',
    'truncate',
]