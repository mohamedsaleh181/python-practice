#Given a list of numbers, write a function that returns a list that has all duplicate elements removed and is sorted from least to greatest value.

def unique_sort(lst):
	# implement code here
	x = list(set(lst))
	x.sort()
	return x

result = unique_sort([2,2,1,1,1,3])
print(result) # should be [1,2,3]