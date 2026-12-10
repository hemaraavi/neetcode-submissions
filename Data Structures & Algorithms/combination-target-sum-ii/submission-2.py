class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        nums.sort()
        def backtrack(combination,index):
            if sum(combination) > target:
                return
            if sum(combination) == target:
                result.append(combination.copy())
            for j in range(index,len(nums)):
                if j > index and nums[j] == nums[j-1]:
                    continue
                combination.append(nums[j])
                backtrack(combination,j+1)
                combination.pop()
            return
        backtrack([],0)
        return result