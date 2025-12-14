# Write a function called mood_today that takes in a current mood and 
# return a sentence in the following format: Today, I am feeling {mood}. However, if no argument is passed, return Today, I am feeling neutral.

def mood_today(mood=None):
	mod = mood or "neutral"
	return f"Today, I am feeling {mod}"
print(mood_today())