# class testing:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
#     def add(self):
#         return self.a + self.b
# t1 = testing(10,30)
# print(t1.add())
        
# a= 10
# b = 20
# c = a,b
# print(c) 

# class testing:
#     def __init__(self):
#         pass
#     def add(self,a ,b):
#         return a + b
#     def add(self,a ,b,c):
#         return a + b + c
# t1 = testing()
# print(t1.add(10,30)) #error: add() missing 1 required positional argument: 'c'
# print(t1.add(10,30,40))

# funtion overloading
def test(*args, **kwargs):
    print(args)
    print(kwargs)

test(10,20,30,40,50, name = "Rohit", age = 20)

   
   
   

