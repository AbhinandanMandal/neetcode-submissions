class Solution:
    def longestPalindrome(self, s: str) -> int:
        # This problem can be done via hashmap counting
        # when the counting of any character is even then there must be a paliendrome
        # And after all that computation, if character got any odd, then we can increment the result by 1 (only a single time btw)
        count = defaultdict(int)
        res=0

        # Working for the even part
        for c in s:
            count[c] +=1
            if count[c]%2==0:
                res+=2
        
        # Working for odd part
        for cnt in count.values():
            if cnt%2!=0:
                res+=1
                break
        return res # the final number of paliendrome