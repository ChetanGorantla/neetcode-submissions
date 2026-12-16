class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # add temperatures to the stack
        # only add temps that are decreasng
        # when we find the first breakage we need to update all those indices
        stack = []
        out = [0]*len(temperatures)
        for i in range(len(temperatures)):
            
            while stack and stack[-1][0] < temperatures[i]:
                curr = stack.pop()
                out[curr[1]] = i-curr[1]
            stack.append((temperatures[i], i))
            #print(stack)
        return out
