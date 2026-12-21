# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        # curr_leafs_num_pow = 0
        stack = [root]
        while stack:
            lvl_size = len(stack)
            for i in range(lvl_size):
                curr = stack.pop(0)
                if curr:
                    # tree_list.append(curr.val)
                    if i == 0:
                        res.append(curr.val)
                    if curr.right:
                        stack.append(curr.right)
                    if curr.left:
                        stack.append(curr.left)

        return res