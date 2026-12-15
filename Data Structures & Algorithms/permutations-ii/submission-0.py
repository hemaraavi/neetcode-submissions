class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        result = []
        used = [False] * len(nums)

        def backtrack(permutation):
            if len(permutation) == len(nums):
                if permutation not in result:
                    result.append(permutation.copy())
                return
            for i in range(len(nums)):
                if used[i]:            # skip anything already in the permutation
                    continue
                used[i] = True
                permutation.append(nums[i])
                backtrack(permutation)
                permutation.pop()      # undo the choice
                used[i] = False

        backtrack([])
        return result
