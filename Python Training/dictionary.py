a = {14: 'MIRAGE', 15: 'DOLL', 16: 'VOLLEY'}
print(a)
print(id(a))

print(a[14])

a[17] = "DON"
print(a)

del a[15]
print(a)

# del a
# print (a)

# a.clear()
# print(a)

print(14 in a)
# get dosenot throw error but direct access do
print(a.get(14)) 

new_a = a.copy()
print(id(new_a))

c =a.keys()
print(c)
print(a.values())
print(a.items())

a.update({17: 'HARLEY', 18: 'NINJA'})
print(a)

# a.pop(17)
# print(a)
# a.popitem()
# print(a)