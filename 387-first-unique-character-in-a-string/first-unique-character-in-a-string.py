class Solution:
    def firstUniqChar(self, s: str) -> int:

        ch_freq = {}
        for ch in s:
            ch_freq[ch] = ch_freq.get(ch,0)+1

        for index,value in enumerate(s):
            if ch_freq[value] == 1:
                return index
        return -1

        