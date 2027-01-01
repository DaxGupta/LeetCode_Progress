# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:

        def dfs(root):
            if not root:
                return [True,0]
            
            left_balanced,left_depth = dfs(root.left)
            right_balanced,right_depth = dfs(root.right)

            is_balanced = left_balanced and right_balanced and abs(left_depth-right_depth)<=1

            return [is_balanced,1+max(left_depth,right_depth)]
        
        return dfs(root)[0]