def testing():
    print("This is a testing function")
    return "testing function return value"
def my_decorator(func):
    def wrapper():
        print("Before calling the function")
        result = func()
        print("After calling the function")
        return result
    return wrapper
testing = my_decorator(testing)
print(testing()) 
# above we wrote the logic to build the decorator.......   

# def testing():
#     print("This is a testing function")
#     return "testing function return value"
# def my_decorator(func):
#     def wrapper(*args):
#         print("Before calling the function")
#         result = func(*args)
#         print("After calling the function")
#         return result
#     return wrapper
# testing = my_decorator(testing)
# print(testing()) 

# def myfunctionUrlApi(apiUrl):
#     print(f"executing myfunctionUrlApi fuvvction value:  {apiUrl}")
#     return {"response" : True, "message": "API executed successfully"}

# myfunctionUrlApi = my_decorator(myfunctionUrlApi)
# print(myfunctionUrlApi("google.com"))