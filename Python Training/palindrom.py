# def palindrome(x):
#     if x < 0:
#         return False
#     a = str(x)
#     left = 0
#     right = len(a)-1
    
#     while left < right:
#         if a[left] != a[right]:
#             return False
#         left += 1
#         right -= 1
#     return True
# print(palindrome(121))

def palindrome(x):
    # if x < 0:
    #     return False
    # a = str(x)
    left = 0
    right = len(x)-1
    
    while left < right:
        if x[left] != x[right]:
            return False
        left += 1
        right -= 1
    return True
print(palindrome("racecar"))
    
    