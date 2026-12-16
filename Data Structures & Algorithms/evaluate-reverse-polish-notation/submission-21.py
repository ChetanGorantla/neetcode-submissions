class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # whenever we encounter a number, add it to the stack
        # whenever we encounter an op, we pop twice and
        # compute and add result back
        # return last element
        stack = []
        for token in tokens:
            if token == "+":
                stack.append(int(stack.pop() + stack.pop()))
            elif token == "-":
                stack.append(int(-stack.pop() + stack.pop()))
            elif token == "*":
                stack.append(int(stack.pop() * stack.pop()))
            elif token == "/":
                first = stack.pop()
                second = stack.pop()
                val = second/first
                if val < 0:
                    stack.append(int(math.ceil(val)))
                else:
                    stack.append(int(math.floor(val)))
                
            else:
                stack.append(int(token))
            #print(stack[-1])
        
        return stack[-1]


                