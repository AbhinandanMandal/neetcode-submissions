class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for i in range(len(s)):
            if s[i]!="]":
                stack.append(s[i])
            else:
                # If there is a closing bracket ] then we look for an opening bracket [ and upto that, we take all the substrings
                substr = ""
                while stack[-1]!="[":
                    substr = stack.pop() + substr
                stack.pop() # Removing the [ from the stack
                # Then we also need to look what int after the opening bracket [, that is k[] then we'll look for k
                k = ""
                while stack and stack[-1].isdigit():
                    k = stack.pop() + k
                stack.append(int(k) * substr)
        return "".join(stack)
        