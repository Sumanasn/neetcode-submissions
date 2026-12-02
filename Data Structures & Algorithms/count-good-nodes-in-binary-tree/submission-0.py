# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        def counter(root, prev_val):
            nonlocal count
            if not root:
                return
            if root.val >= prev_val:
                count += 1
            counter(root.left, max(prev_val, root.val))
            counter(root.right, max(prev_val, root.val))

        if root is None:
            return 0

        counter(root, root.val)
        return count

        