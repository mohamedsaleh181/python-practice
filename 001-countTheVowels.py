# Create a function called count_vowels that returns the total amount of vowels in a string. (a, e, i, o, u)

def count_vowels(string):
	# implement code here to count vowels
	count=0
	for x in string:
		if x.lower() in "oeiau":
			count += 1
	return count

result = count_vowels('example') # should be 3
print(result)