class Solution:
    def thirdMax(self, nums: list[int]) -> int:        
        sorted_lst = list(sorted(set(nums)))

        if len(sorted_lst) >= 3:
            return sorted_lst[-3]
        else:
            return sorted_lst[-1]
            

        