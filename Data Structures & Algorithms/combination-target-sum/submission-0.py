class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        def backtrack(combination,index):
            if sum(combination) > target:
                return
            if sum(combination) == target:
                result.append(combination.copy())
            for j in range(index,len(nums)):
                combination.append(nums[j])
                backtrack(combination,j)
                combination.pop()
            return
        backtrack([],0)
        return result