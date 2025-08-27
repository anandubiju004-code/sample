def sample(a, b):
    a, b = b, a
    print(a, b)
    return a, b   # return swapped pair

sample(3, 5)
