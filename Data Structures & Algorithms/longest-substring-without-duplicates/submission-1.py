class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        duplicates = set()
        l = 0
        max_substr = 0

        for r in range(len(s)):
            while s[r] in duplicates:
                duplicates.remove(s[l])
                l += 1
            
            duplicates.add(s[r])
            max_substr = max(max_substr, r - l + 1)
        
        return max_substr