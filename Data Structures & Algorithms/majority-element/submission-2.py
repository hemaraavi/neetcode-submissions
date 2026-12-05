from collections import Counter
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        dict_1= Counter(nums)
        for each_key,val in dict_1.items():
            if val > (len(nums))//2:
                return each_key
        return -1