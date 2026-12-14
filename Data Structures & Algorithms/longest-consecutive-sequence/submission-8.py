class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # length of the longest consecutive sequence
        # maintain running tracks?
        # {last val : lenght of track}
        # when we get to a new number, compare against all last vals
        # and see if we can extend

        # we handle duplicates by taking max and discarding lower
        # this would be used if it was guaranteed to be in increasing order
        """
        tracks = defaultdict(int)
        maxtrack = -1
        for num in nums:
            last = num-1
            # update this track extension or new track
            tracks[num] = max(tracks[num], 1 + tracks[last])
            if tracks[num] > maxtrack:
                maxtrack = max(maxtrack, tracks[num])
        
        return maxtrack
        """

        # bro just use set behavior
        numset = set(nums)
        maxlen = 0
        visited = set()
        for num in numset:
            if num in visited:
                continue
            # look as far left and right as possible
            tmp1 = num
            tmp2 = num
            visited.add(num)
            while tmp1-1 in numset:
                tmp1-=1
                visited.add(tmp1)
            while tmp2+1 in numset:
                tmp2+=1
                visited.add(tmp2)
            
            maxlen = max(maxlen, tmp2-tmp1+1)
        return maxlen
            
        
            
        
            
            