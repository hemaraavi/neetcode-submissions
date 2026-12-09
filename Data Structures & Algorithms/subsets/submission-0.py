class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        def backtrack(i,subset):
            nonlocal result
            result.append(subset.copy())
            if len(subset) == len(nums):
                return
            for j in range(i,len(nums)):
                subset.append(nums[j])
                backtrack(j+1,subset)
                subset.pop()
        backtrack(0,[])
        return result