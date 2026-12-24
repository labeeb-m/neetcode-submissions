class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap = {}

        for char in s:
            if char in hashmap: 
                hashmap[char] += 1
            else:
                hashmap[char] = 1

        for char_ in t:
            if char_ in hashmap:
                hashmap[char_] -= 1
            else:
                hashmap[char_] = 1

        for key in hashmap:
            if hashmap[key] != 0:
                return False
        
        return True