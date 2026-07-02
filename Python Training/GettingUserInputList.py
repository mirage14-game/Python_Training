# n = []
# a = int(input("Enter the Number of Iterations: "))

# for i in range(a):
#     n.append(input("Enter the Value: "))
# print(n)

a = [10, 20, 40, 10, 'MIRAGE']
b = [100, 200, 3000]
a.insert(3,'VOLLEY')
print(a)
a.pop(3)
print(a)
print(a.index(20))

a.append(b)
print(a)
c = [10, 20, 40, 10, 'MIRAGE']
d = [100, 200, 3000]
c.extend(d)
print(c)
print(c.count(10))
# print(c.sort())

# a.reverse()
# print(a)


