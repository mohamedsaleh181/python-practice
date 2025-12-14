"""Write a function called is_palindrome that takes in a string as input and returns True if the string is a palindrome and False otherwise.

A palindrome is a word, phrase, number, or other sequence of characters that reads the same forward and backward, ignoring spaces, punctuation, and letter casing.

Examples: racecar, bob, A man, a plan, a canal, Panama!, 12321
"""
import string
def is_palindrome(text):
	table = str.maketrans('', '', string.punctuation)
	test = text.translate(table).strip().lower().replace(" ", "")
	return test == test[::-1]

print(is_palindrome("racecar"))