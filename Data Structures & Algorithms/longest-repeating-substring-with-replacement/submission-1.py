class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        longest = 0
        freq = {}
        
        for r in range(len(s)):
            freq[s[r]] = freq.get(s[r], 0) + 1
            
            max_freq = max(freq.values())
            other_freq = sum(freq.values()) - max_freq
            while other_freq > k:
                freq[s[l]] = freq[s[l]] - 1
                l += 1
                
                max_freq = max(freq.values())
                other_freq = sum(freq.values()) - max_freq
            
            longest = max(longest, r - l + 1)

        return longest