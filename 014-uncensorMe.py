# Someone has attempted to censor my strings by replacing every vowel with a "*". Write a function called uncensor which accepts a censored string and a string of the censored vowels, return the original uncensored string.

def uncensor(censored_string, vowels):
    uncensored_string = censored_string
    for x in vowels:
        uncensored_string = uncensored_string.replace("*",x,1)
	
    return uncensored_string
print(uncensor("l*k* th*s", "iei"))