"""Write a function called "multiplication_table" that accepts a size parameter. Return a nested array to represent the table.

Example: multiplication_table(5)
[[0, 1, 2,  3,  4,  5],
 [1, 1, 2,  3,  4,  5],
 [2, 2, 4,  6,  8,  10],
 [3, 3, 6,  9,  12, 15],
 [4, 4, 8,  12, 16, 20],
 [5, 5, 10, 15, 20, 25]]
"""
def multiplication_table01(size):
	table = []
	for x in range(1, size+1):
		test = list(range(x, x*size+1, x))
		test.insert(0,x)
		table.append(test)
	
	table.insert(0,list(range(6)))
	return table
	
print(multiplication_table01(5))
#Another solution from website:
def multiplication_table02(size):
	table = []

	for i in range(size + 1):
		row = []
		for j in range(size + 1):
			if i == 0:
				row.append(j)
			elif j == 0:
				row.append(i)
			else:
				row.append(i * j)
		table.append(row)

	return table
print(multiplication_table02(5))
