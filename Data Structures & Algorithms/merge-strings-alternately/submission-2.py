class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n, m = len(word1), len(word2)
        word = ""
        for i in range(n + m):
            if i < n:
                word += word1[i]
            if i < m:
                word += word2[i]
            if i > n and i > m:
                return word
        return word