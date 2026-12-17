class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # check if windows of size s1 in s2
        # match frequency counts
        # slide the window
        if len(s1) > len(s2):
            return False
        r=-1
        match = [0]*26
        for char in s1:
            match[ord(char)-ord('a')]+=1
        curr = [0]*26
        for l in range(0, len(s2)-len(s1)+1):
            # consume this l
            #curr[ord(s2[l])-ord('a')]+=1

            while r-l+1 < len(s1):
                r+=1
                # consume this r
                curr[ord(s2[r])-ord('a')]+=1
            #print(curr)
            if curr == match:
                return True

            
            # extend away from this l
            curr[ord(s2[l])-ord('a')]-=1
        
        return False