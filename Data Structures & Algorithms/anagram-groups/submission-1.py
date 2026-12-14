class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # we need to map character sets to their groups
        groups = defaultdict(list)

        for curr in strs:
            freq = [0]*26
            for i in range(len(curr)):
                freq[ord(curr[i])-ord('a')]+=1
            
            currset = tuple(freq)
            groups[currset].append(curr)
        
        out = []
        for key in groups:
            out.append(groups[key])
        
        return out