class Solution:
    def firstUniqChar(self, s: str) -> int:
        # Idea is to store in a hashmap, characters and their number of countings
        # return the character that has first counting as 1
        hashmap={}
        for char in s:
            hashmap[char] = hashmap.get(char, 0)+1
        
        # for k,v in hashmap.items():
        #     if v==1:
        #         return s.index(k)
        # return -1
        # Replacing the above with the code below
        for i, char in enumerate(s):
            if hashmap[char] == 1:
                return i
        return -1
