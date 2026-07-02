from functools import reduce

a = [10, 20, 5, 60, 70, 90, 40, 50]


# def add_numbers(x, num):
#     return x + num


# result = reduce(add_numbers, a)
# print(result)

# with lambda function
result = reduce(lambda acc, n: acc + n, a)
print(result)