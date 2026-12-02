# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        new_node=TreeNode(val)
        if root is None:
            root=new_node
            return root
            
        def bst(root,new_node):
            if new_node.val > root.val:
                if root.right is None:
                    root.right=new_node
                else:
                    bst(root.right,new_node)

            else:
                if root.left is None:
                    root.left=new_node
                else:
                    bst(root.left,new_node)
        bst(root,new_node)
        return root
        