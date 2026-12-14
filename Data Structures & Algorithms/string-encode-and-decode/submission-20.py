class Solution:
    # we need to have an int that defines how many 
    # strings we have, and the following n ints define
    # the lengths of each
    # then we put all the strings back to back
    # add a delimeter between all the ints

    def encode(self, strs: List[str]) -> str:
        n = len(strs)
        out = [str(n)]
        for s in strs:
            out.append(str(len(s)))
        out.append("".join(strs))

        return " ".join(out)
        
        
        
    def decode(self, s: str) -> List[str]:
        # parse the first integer
        # len n1 n2... s1s2...
        print(s)
        i = 0
        n = 0
        while i < len(s) and s[i] != " ":
            n*=10
            n+=int(s[i])
            i+=1
        i+=1
        c = 0
        lengths = []
        #print("Reading lengths from ", i, s[i])
        while c < n:
            
            currlen = 0
            while s[i] != " ":
                currlen *= 10
                currlen += int(s[i])
                i+=1
            lengths.append(currlen)
            i+=1
            c+=1

        #print("Reading words from ", i, s[i])
        out = []
        for currlen in lengths:
            out.append(s[i:i+currlen])
            i+=currlen
        
        return out