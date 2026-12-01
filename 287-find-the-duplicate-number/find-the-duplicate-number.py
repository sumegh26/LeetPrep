class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        seen = set()
        duplicate = set()

        for num in nums:
            if num in seen:
                duplicate.add(num)

            else:
                seen.add(num)

        return duplicate.pop()