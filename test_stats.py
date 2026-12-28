from stats import stats

def test_newline_separates_words():
    result = stats("hello\nworld")
    assert result["word_count"] == 2

def test_unique_word():
    result = stats("Hello, Hello, Hello, How are you?")
    assert result["unique_count"] == 4

def test_case_sensitivity():
    result = stats("Hello hello")
    assert result["word_count"] == 2
    assert result["unique_count"] == 1

def test_top_words():
    result = stats("Hello, Hello, Hello, How are you? What about you")
    assert result["top_words"][0] == 'hello'
    assert result["top_words"][1] == 'you'

def test_new_line():
    result = stats("Hello\nworld")
    assert result["word_count"] == 2

def test_blank_text():
    result_1 = stats("")
    result_2 = stats("  ")
    assert result_1["word_count"] ==  0 and result_2["word_count"] ==  0