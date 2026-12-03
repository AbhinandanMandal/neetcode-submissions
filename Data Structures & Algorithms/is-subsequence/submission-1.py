class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i=j=0
        while (i<len(s) and j<len(t)):
            if s[i]==t[j]:
                i+=1
                j+=1
            else:
                j+=1
        if i == len(s):
            return True
        else:
            return False
        """
        An example, let say s = node (4), t = neetcode
        i,j = 0,0
        s[i] == t[j], then i=j=1, then j = 5, i =2, j =6,7,8, i then 3,4
        So, i = 4 = len(s), so subsequence is True
        """

        