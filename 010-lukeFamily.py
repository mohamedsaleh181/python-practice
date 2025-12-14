"""Luke Skywalker has family and friends. Help him remind them who is who. Given a string with a name, return the relation of that person to Luke.

format the returned string as Luke, I am your {relation}.
"""
relationTable = {
	'Darth Vader': 'father',
	'Leia': 'sister',
	'Han': 'brother in law',
	'R2D2': 'droid'
}

def relation_to_luke(name):
	# use the provided dictionary to find the relation to the name.
	relation = relationTable.get(name,"out from the family")
	return f"Luke, I am your {relation}."

result = relation_to_luke("R2D2")
print(result) # Should be "Luke, I am your droid."