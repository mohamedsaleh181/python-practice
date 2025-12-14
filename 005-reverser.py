"""The function reverse takes a string as input and returns that string in reverse order, with the opposite case.

the following string method may help: swapcase
"""
def reverse(txt):
	return "".join(list(txt.swapcase())[::-1])
print(reverse("Hello World"))