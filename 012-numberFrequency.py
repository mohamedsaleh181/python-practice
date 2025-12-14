"""Write a function called highest_frequency that takes a list of integers as input and returns a list of integers that have the highest frequency. If multiple integers have the same highest frequency, all of them should be included in the list.

For example, given the list [1, 3, 2, 2, 1, 1, 4, 2, 4, 3], the function should return [1, 2], as both 1 and 2 appear 3 times in the list, which is the highest frequency among all integers.
"""
def highest_frequency(lst):
    count = {}
    max_freq = 0
    result = []

    for x in lst:
        if x not in count:
            count[x] = 1
        else:
            count[x] += 1

        if count[x] == max_freq:
            result.append(x)
        elif count[x] > max_freq:
            max_freq = count[x]
            result.clear()
            result.append(x)

    return result


print(highest_frequency([1, 3, 2, 2, 1, 1, 4, 2, 4, 3]))