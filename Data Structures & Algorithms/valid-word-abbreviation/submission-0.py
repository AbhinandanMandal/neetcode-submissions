class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        i, j = 0, 0
        n, m = len(word), len(abbr)

        while i < n and j < m:
            if abbr[j].isalpha():
                if word[i] != abbr[j]:
                    return False
                i += 1
                j += 1
            else:
                # Leading zero or zero-length replacement is invalid
                if abbr[j] == '0':
                    return False
                
                # Parse the full multi-digit number
                num = 0
                while j < m and abbr[j].isdigit():
                    num = num * 10 + int(abbr[j])
                    j += 1
                
                # Skip 'num' characters in word
                i += num

        return i == n and j == m
            