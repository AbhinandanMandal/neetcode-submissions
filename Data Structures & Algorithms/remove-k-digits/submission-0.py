class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        # We need to follow a monotonic stack policy, where, 
        # the final output would be the least smallest numbers
        # so, need to follow algorithmic style in ordered manner
        # more algorithmic defination is in https://share.gemini.google/FE38dqwiyAWC
        stack=[]
        for digit in num:
            while k>0 and stack and stack[-1]>digit:
                stack.pop()
                k-=1
            stack.append(digit)
        
        # if still k>0 then
        if k>0:
            # we'll remove digits from the end
            stack = stack[:-k]

        result = "".join(stack).lstrip("0")
        return result if result else "0"
        

