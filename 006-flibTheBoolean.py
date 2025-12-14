"""Write a function called reverse that reverses a boolean value and returns the string "boolean expected" if another variable type is given.

The type or isinstance methods may help.
"""
def reverse(arg):
	if isinstance(arg, bool):
		return not arg
	else: return "boolean expected"
print(reverse(False))