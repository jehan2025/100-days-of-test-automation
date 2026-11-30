

from palindrome import is_palindrome
#A palindrome reads the same forwards and backwards, like "level". Write three tests in test_palindrome.py for a function is_palindrome(text) that returns True or False:

# A True case: one input that is a palindrome
# A False case: one input that isn't
# An edge case: something unusual, like an empty string ""


def test_is_palindrome_true():
    assert is_palindrome("level") == True
   
def test_is_palindrome_false():
    assert is_palindrome("jehan") == False
    
    
def test_is_palindrome_edge_case():
    assert is_palindrome("") == True
    