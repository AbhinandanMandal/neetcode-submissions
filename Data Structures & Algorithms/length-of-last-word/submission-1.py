class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s_ = s.strip()
        s_list = s_.split()
        return len(s_list[-1])
        