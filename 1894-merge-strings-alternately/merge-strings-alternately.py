class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = []
        maxLen = max(len(word1),len(word2))
        for n in range(maxLen):
            if n < len(word1):
                res.append(word1[n])
            if n < len(word2):
                res.append(word2[n])

        return "".join(res)