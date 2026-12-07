class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        curr = 0
        l = 0
        r = 0
        uniqSet = set()
        while r < len(s):
            while s[r] in uniqSet:
                uniqSet.remove(s[l])
                l += 1
                curr -= 1
            curr += 1
            longest = max(longest, curr)
            uniqSet.add(s[r])
            r += 1
        
        return longest

