class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # maintain a maxheap of (distance, point)
        # whenever the maxheap exceeds k, pop
        heap = []

        for point in points:
            x, y = point[0], point[1]
            distance = math.sqrt(x**2 + y**2)
            heapq.heappush(heap, (-distance, point))
            if len(heap) > k:
                heapq.heappop(heap)
        
        out = []
        for _, point in heap:
            out.append(point)
        
        return out
