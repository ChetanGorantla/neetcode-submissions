class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # maintain a hashmap of all the keys and counts
        # naiive option is to sort and see if theyre
        # equivalent but that's O(nlogn)
        # faster approach is O(n) where we get the
        # char counts and compare
        if len(s) != len(t):
            return False

        n = len(s)
        s_map = defaultdict(int)
        t_map = defaultdict(int)
        for i in range(n):
            char_s = s[i]
            char_t = t[i]
            s_map[char_s]+=1
            t_map[char_t]+=1
        
        # if they have a different # of unique characters then they're not anagrams
        if len(s_map) != len(t_map):
            return False
        
        # same length, go through all keys
        for key in s_map:
            if s_map[key] != t_map[key]:
                return False
        
        return True
