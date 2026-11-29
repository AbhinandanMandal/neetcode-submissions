class Solution:
    def minOperations(self, s: str) -> int:
        # So, there are two possible ways to start this question
        # 1. Either we think, the combination would be 010101 or 101010 etc.
        count=0
        for i, ch in enumerate(s):
            # i index, char in value (character)
            # We're expecting 0 cause, in our mind, we thought of 010101... sequence
            expected='0' if i%2 == 0 else '1'
            if ch!=expected:
                count+=1
        return min(count, len(s)-count)
        

        