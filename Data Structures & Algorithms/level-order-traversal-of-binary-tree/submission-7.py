# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        stack = [root]
        while stack:
            lvl_tree = len(stack)
            lvl_res = []
            for i in range(lvl_tree):
                curr = stack.pop(0)
                if curr:
                    lvl_res.append(curr.val)
                    if curr.left:
                        stack.append(curr.left)
                    if curr.right:
                        stack.append(curr.right)
            if lvl_res:
                res.append(lvl_res)

        return res