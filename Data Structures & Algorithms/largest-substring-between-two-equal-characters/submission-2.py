class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        # We can also solve the problem using hashmap
        char_index = {}
        res = -1
        
        for i, c in enumerate(s):
            if c in char_index:
                # if the character already in hashamp then, 
                # then we need to find the length of longest substring
                res = max(res, i - char_index[c]-1) # i (present index) - char_index[c] (previous character index) - 1 (getting total length between them)

            else:
                char_index[c] = i
        return res



        # Brute force approach for this problem is
        # This is leads to O(n^2) problem
        # n = len(s)
        # ans = -1

        # for i in range(n):
        #     for j in range(n-1, i, -1):
        #         if s[i]==s[j]:
        #             ans = max(ans, j-i-1)
        #             break
        # return ans
