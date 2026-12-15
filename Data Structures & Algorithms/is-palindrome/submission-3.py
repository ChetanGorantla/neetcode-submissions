class Solution:
    def isPalindrome(self, s: str) -> bool:
        # we need to work outside in
        # we need to skip all non alphanumeric
        alphanumeric = set()
        for i in range(26):
            alphanumeric.add(chr(ord('a')+i))
        for i in range(10):
            alphanumeric.add(str(i))
        #print(alphanumeric)
        l = 0
        r = len(s)-1
        s = s.lower()
        #print(s)
        while l < r:
            # skip all non alphanumeric
            if s[l] not in alphanumeric:
                l+=1
                continue
            if s[r] not in alphanumeric:
                r-=1
                continue
            #print(l, r)

            if s[l] != s[r]:
                return False
            l+=1
            r-=1
        
        return True