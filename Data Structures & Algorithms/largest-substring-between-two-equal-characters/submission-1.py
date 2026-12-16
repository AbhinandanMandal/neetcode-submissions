class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        # Brute force approach for this problem is
        n = len(s)
        ans = -1

        for i in range(n):
            for j in range(n-1, i, -1):
                if s[i]==s[j]:
                    ans = max(ans, j-i-1)
                    break
        return ans