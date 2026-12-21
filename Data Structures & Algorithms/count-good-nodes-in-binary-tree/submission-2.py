# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        stack = deque([(root, -101)])
        good_count = 0
        while stack:
            curr, curr_max = stack.popleft()
            if curr.val >= curr_max:
                curr_max = curr.val
                good_count += 1
            if curr.left:
                stack.append((curr.left, curr_max))
            if curr.right:
                stack.append((curr.right, curr_max))
        return good_count