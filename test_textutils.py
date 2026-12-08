from textutils import slugify, word_count


def test_word_count_counts_words():
    assert word_count("one two  three") == 3


def test_word_count_empty():
    assert word_count("") == 0


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_slugify_collapses_and_trims():
    assert slugify("  Hello,   World!  ") == "hello-world"


def test_slugify_empty_and_punctuation_only():
    assert slugify("") == ""
    assert slugify("!!!") == ""
