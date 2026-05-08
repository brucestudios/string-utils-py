import string_utils.core as core

def test_reverse_string():
    assert core.reverse_string("hello") == "olleh"
    assert core.reverse_string("") == ""
    assert core.reverse_string("a") == "a"

def test_capitalize_words():
    assert core.capitalize_words("hello world") == "Hello World"
    assert core.capitalize_words("hello   world") == "Hello   World"
    assert core.capitalize_words("") == ""

def test_remove_punctuation():
    assert core.remove_punctuation("hello, world!") == "hello world"
    assert core.remove_punctuation("!!!") == ""
    assert core.remove_punctuation("") == ""

def test_count_words():
    assert core.count_words("hello world") == 2
    assert core.count_words("   hello   world   ") == 2
    assert core.count_words("") == 0

def test_is_palindrome():
    assert core.is_palindrome("Racecar") == True
    assert core.is_palindrome("hello") == False
    assert core.is_palindrome("A man, a plan, a canal: Panama") == True

def test_to_snake_case():
    assert core.to_snake_case("HelloWorld") == "hello_world"
    assert core.to_snake_case("helloWorld") == "hello_world"
    assert core.to_snake_case("hello-world") == "hello_world"
    assert core.to_snake_case("hello world") == "hello_world"

def test_to_camel_case():
    assert core.to_camel_case("hello_world") == "helloWorld"
    assert core.to_camel_case("Hello_world") == "helloWorld"
    assert core.to_camel_case("hello-world") == "helloWorld"
    assert core.to_camel_case("hello world") == "helloWorld"

def test_truncate():
    assert core.truncate("hello world", 5) == "he..."
    assert core.truncate("hello", 10) == "hello"
    assert core.truncate("", 5) == ""