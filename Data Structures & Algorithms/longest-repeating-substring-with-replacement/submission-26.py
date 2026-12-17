class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # in our window we need to have two characters
        # where the min between them is less than or equal to
        # k
        # if this is not satisfied we need to compress the window
        l = 0
        maxlen = 0
        maxfreq = 0
        size = 0
        freq = defaultdict(int)
        for r in range(len(s)):
            freq[s[r]]+=1
            size+=1
            maxfreq = max(maxfreq, freq[s[r]])

            while size-maxfreq > k:
                freq[s[l]]-=1
                size-=1
                l+=1
            
            maxlen = max(maxlen, size)
        
        return maxlen
            
