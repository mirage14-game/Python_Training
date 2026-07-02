def Twosum(list, target):
    seen = {}
    
    for index, element in enumerate(list):
        find_another = target - element
        if find_another in seen:
            return [seen[find_another],index]
        seen[element] = index
    return []

list = [2,11,7,15]

target = 9


print(Twosum(list, target))