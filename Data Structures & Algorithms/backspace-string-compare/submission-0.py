class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        # This problem can be solved via stack
        # we'll add characters into stack when there is no #, and remove the latest add when # is there

        def build(string:str)->list[str]:
            stack=[]
            for char in string:
                if char!='#':
                    stack.append(char)
                elif stack: 
                    stack.pop() # if the char is # then popping the recent one
            return stack
        return build(s) == build(t)
        
        