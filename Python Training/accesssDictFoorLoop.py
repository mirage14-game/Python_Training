# a = {14: 'MIRAGE', 15: 'DOLL', 16: 'VOLLEY'}
# for i in a:
    
#     print(i,a[i])

# userinput dict and for loop
a = {}
n = int(input("Enter no of Elements: "))
for i in range(n):
    b = input("Enter the Key: ")
    c = input("Enter the Value: ")
    a.update({b:c})
print(a)
     
