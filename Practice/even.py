def get_evens(numbers):
    evens = []
    for i in numbers:
        if i%2==0:
            evens.append(i)
    return evens

print(get_evens([1, 2, 3, 4, 5, 6]))   # should show [2, 4, 6]