class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
    
        tDict = {}
        
        for char in t:
            tDict[char] = tDict.get(char, 0) + 1

        windowDict = {}
        l = 0
        
        res = [-1, -1]
        resLen = float("infinity")

        have = 0
        need = len(tDict)

        for r in range(len(s)):
            windowDict[s[r]] = windowDict.get(s[r], 0) + 1

            if s[r] in tDict and windowDict[s[r]] == tDict[s[r]]:
                have += 1
            
            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1
                
                windowDict[s[l]] -= 1

                if s[l] in tDict and windowDict[s[l]] < tDict[s[l]]:
                    have -= 1

                l += 1
        l, r = res
        
        if resLen != float("infinity"):
            return s[l : r + 1]
        else:
            return ""