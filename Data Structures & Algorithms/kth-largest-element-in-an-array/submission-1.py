class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # maintain a minheap
        # whenever gets > k, pop
        heap = []
        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > k:
                heapq.heappop(heap)
        
        return heap[0]