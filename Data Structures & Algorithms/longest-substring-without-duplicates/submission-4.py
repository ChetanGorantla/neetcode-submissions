class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # while this character is in our set, move our l
        # until it isn't anymore, then add this char
        l = 0
        window = set()
        maxlen = 0
        for r in range(len(s)):
            while s[r] in window:
                window.remove(s[l])
                l+=1
            window.add(s[r])
            maxlen = max(maxlen, r-l+1)
        
        return maxlen