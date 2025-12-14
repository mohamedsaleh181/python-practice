"""Write a function called double_characters that accepts a string. The function should return a string, with each character in the original string doubled.

If you send the function "now" as a parameter, it should return "nnooww" and if you send "123a!", it should return "112233aa!!"
"""
def double_characters(string):
	# Implement code here
	doubled = "".join([char*2 for char in string])
	return doubled

result = double_characters("test")
print(result)