# String Utils

A simple Python utility for common string manipulation tasks.

## Installation

```bash
pip install string-utils-py
```

Or clone the repository and install in development mode:

```bash
git clone https://github.com/brucestudios/string-utils-py.git
cd string-utils-py
pip install -e .
```

## Usage

```python
from string_utils.core import reverse_string, capitalize_words, remove_punctuation

# Reverse a string
print(reverse_string("hello"))  # "olleh"

# Capitalize each word
print(capitalize_words("hello world"))  # "Hello World"

# Remove punctuation
print(remove_punctuation("hello, world!"))  # "hello world"
```

## Functions

- `reverse_string(s)`: Return the reversed string.
- `capitalize_words(s)`: Return the string with each word capitalized.
- `remove_punctuation(s)`: Return the string with all punctuation removed.
- `count_words(s)`: Return the number of words in the string.
- `is_palindrome(s)`: Check if the string is a palindrome (ignoring case and non-alphanumeric).
- `to_snake_case(s)`: Convert a string to snake_case.
- `to_camel_case(s)`: Convert a string to camelCase.
- `truncate(s, length, suffix='...')`: Truncate string to given length, adding suffix if truncated.

## Running Tests

```bash
python -m pytest tests/
```

## License

MIT