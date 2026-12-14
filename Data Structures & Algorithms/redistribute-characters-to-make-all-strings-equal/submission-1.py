class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        # We can simplify this problem by hashmap (that also found by me)
        # But what happens when there is stuff like ["aab", "aaab", "ab"], where a = 6, b =2. In this case, we check, if counting of character % len(word)==0 then it's properly distributed else not
        hashmap = {}
        joined_word = "".join(words)
        for char in joined_word:
            hashmap[char] = hashmap.get(char, 0)+1
        for v in hashmap.values():
            if v%len(words)!=0:
                return False
        return True
