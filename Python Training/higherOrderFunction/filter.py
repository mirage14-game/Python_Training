a = [10,20,5,60,70,90,40,50]

def high_marks(n):
    if n >= 60:
        return True
result = list(filter(high_marks, a))
print(result)
print(type(result))

# # lambda is a anonymous funtion NA GHR NA ATA NA PATA
# result = list(filter(lambda n : (n>=60), a))
# print(result)
# print(type(result))