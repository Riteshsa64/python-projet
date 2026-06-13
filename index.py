from functools import reduce

# List
l = [1, 2, 3, 4, 5]

# Map example: square of numbers
square = lambda x: x * x
sq_list = map(square, l)
print(list(sq_list))

# Filter example: even numbers
def even(n):
    return n % 2 == 0

only_even = filter(even, l)
print(list(only_even))

# Reduce example: sum and multiplication
def add(a, b):
    return a + b

mul = lambda x, y: x * y

print(reduce(add, l))
print(reduce(mul, l))
