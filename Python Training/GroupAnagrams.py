def GroupAnagrams(str):
    anagram_map = {}
    
    for word in str:
        key = tuple(sorted(word))
        if key not in anagram_map:
            anagram_map[key]= []
        anagram_map[key].append(word)
        
    return list(anagram_map.values())
str = ["eat","tea","tan","ate","nat","bat"]
print(GroupAnagrams(str))