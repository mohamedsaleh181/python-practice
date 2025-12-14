# Write a function called num_layers that returns the thickness (in meters) 
# formatted as a string of a piece of paper after folding it n number of times. The paper starts off with a thickness of 0.0005m.

def num_layers(n):
	thickness = 0.0005
	return f"{thickness*pow(2,n)}m"
print(num_layers(5))