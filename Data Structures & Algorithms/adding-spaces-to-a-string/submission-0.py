class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        # The solution can be done by two pointer, complexity is O(n^2)
        j = 0
        result = []
        
        for i in range(len(s)):
            if j < len(spaces) and i==spaces[j]:
                result.append(" ")
                j+=1
            result.append(s[i])
            
        return "".join(result)