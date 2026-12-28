class Solution:
    def countSubstrings(self, s: str) -> int:
        # return the # of palindromic substrings in s
        # initial intuition:
        # at each index, define l and r
        # expand l and r while equivalent, and add 1 to count
        # walk l and r to alternately increase
        # so that we get l, r -> l, r+1 -> l+1, r+1, etc

        c = 0
        i = 0
        l = 0
        r = 0
        while l < len(s):
            
            templ = l
            tempr = r
            # expand as much as we can from l and r while equivalent
            while templ >= 0 and tempr < len(s) and s[templ] == s[tempr]:
                templ-=1
                tempr+=1
                c+=1
            
            if i % 2 == 0:
                r+=1
            else:
                l+=1
            i+=1
        
        return c
                

