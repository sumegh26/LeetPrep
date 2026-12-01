class Solution:
    def secondHighest(self, s: str) -> int:
        only_digits = set()
        for ch in s:
            if ch.isdigit():
                only_digits.add(int(ch))

        
        sorted_digits = sorted(only_digits)
        print(sorted_digits)
        if len(sorted_digits)<2:
            return -1
        else:
            return sorted_digits[-2]

        