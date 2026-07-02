a = [10,20,5,60,70,90,40,50]
def inc(n):
    return n + 2
result = list(map(inc,a))
print(result)


# # with lambda function
# result = list(map(lambda n : n+2,a))
# print(result)