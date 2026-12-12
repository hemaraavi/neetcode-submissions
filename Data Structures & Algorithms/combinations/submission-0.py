class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result = []
        def backtrack(combination,ind):
            if len(combination) > k:
                return
            if len(combination) == k:
                result.append(combination.copy())
                return
            for j in range(ind,n+1):
                combination.append(j)
                backtrack(combination,j+1)
                combination.pop()
            
        backtrack([],1)
        return result