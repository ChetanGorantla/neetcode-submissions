class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # top most frequent elements
        # use a minheap of (freq, val)
        # maybe minheap isn't optimall because we would have
        # to recopute within the tree
        
        # maybe we just do minheap at the end?
        
        # use bucket sort
        freqs = defaultdict(int)
        for num in nums:
            freqs[num]+=1
        
        # all frequencies have been computed
        # map the frequencies to the values

        buckets = defaultdict(list)

        for val in freqs:
            freq = freqs[val]
            buckets[freq].append(val)
        
        # created the buckets
        # loop backwards from len(nums) to 1
        top = []
        for i in range(len(nums), 0, -1):
            for val in buckets[i]:
                top.append(val)
            
            if len(top) == k:
                break
        
        return top


