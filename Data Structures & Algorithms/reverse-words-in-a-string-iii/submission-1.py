class Solution:
    def reverseWords(self, s: str) -> str:
        slist = list(s)
        n = len(s)
        start = 0

        for end in range(n+1):
            if end == n or slist[end] == " ":
                left, right = start, end-1
                while left<right:
                    slist[left], slist[right] = slist[right], slist[left]
                    left+=1
                    right-=1
                start = end+1
        return "".join(slist)
        
