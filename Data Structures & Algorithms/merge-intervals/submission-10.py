class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # an overlapping interval is one where
        # the ending of the a is >= the beginning of b
        # first sort based on increasing start times
        # combine the two
        intervals.sort()

        stack = []
        for interval in intervals:
            if stack:
                top = stack.pop()
                if top[1] >= interval[0]:
                    stack.append([top[0], max(top[1], interval[1])])
                else:
                    stack.append(top)
                    stack.append(interval)
            else:
                stack.append(interval)
        return stack

