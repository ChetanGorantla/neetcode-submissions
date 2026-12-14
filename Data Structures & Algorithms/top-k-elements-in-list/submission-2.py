class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # top most frequent elements
        # use a minheap of (freq, val)
        # maybe minheap isn't optimall because we would have
        # to recopute within the tree
        
        # maybe we just do minheap at the end?
        freq = defaultdict(int)
        for val in nums:
            freq[val]+=1
        
        minheap = []
        for val in freq:
            heapq.heappush(minheap, (freq[val], val))
            if len(minheap) > k:
                heapq.heappop(minheap)

        out = []
        for (_, val) in minheap:
            out.append(val)
        return out
