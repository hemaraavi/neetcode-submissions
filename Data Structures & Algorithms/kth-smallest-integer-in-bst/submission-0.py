# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def dfs(root,arr):
            if not root:
                return arr
            arr.append(root.val)
            if root.left:
                dfs(root.left,arr)
            if root.right:
                dfs(root.right,arr)
            return arr
        arr = []
        arr = dfs(root,arr)
        arr.sort()
        print(arr)
        return arr[k-1]