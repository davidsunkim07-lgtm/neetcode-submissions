class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1Dict = {}

        for letter in s1:
            s1Dict[letter] = s1Dict.get(letter, 0) + 1
        
        s2Dict = {}
        l = 0

        for r in range(len(s2)):          
            while r - l + 1 > len(s1):
                if s2Dict[s2[l]] == 1:
                    s2Dict.pop(s2[l])
                else:
                    s2Dict[s2[l]] -= 1
                l += 1

            s2Dict[s2[r]] = s2Dict.get(s2[r], 0) + 1
            r += 1

            if s1Dict == s2Dict:
                return True
        
        return False