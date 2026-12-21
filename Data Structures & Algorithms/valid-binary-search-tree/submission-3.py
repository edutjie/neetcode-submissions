# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.rec(root, (-1000000001, 1000000001))

    def rec(self, root, limit):
        (min_limit, max_limit) = limit
        
        if not root:
            return True

        if root.left and (root.left.val >= root.val or root.left.val <= min_limit):
            return False

        if root.right and (root.right.val <= root.val or root.right.val >= max_limit):
            return False

        return self.rec(root.left, (min_limit, root.val)) and self.rec(root.right, (root.val, max_limit))