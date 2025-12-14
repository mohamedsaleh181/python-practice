"""Write a function called index_of_caps that takes a single string as argument and returns an ordered list containing the indices of all capital letters in the string.
index_of_caps("pYtHoN") ➞ [1, 3, 5]
index_of_caps("eQuINoX") ➞ [1, 3, 4, 6]
index_of_caps("determine") ➞ []
"""
def index_of_caps(string):
	arr = [string.index(char) for char in string if char.isupper()]
	arr.sort()
	return arr
print(index_of_caps("pYtHoN"))