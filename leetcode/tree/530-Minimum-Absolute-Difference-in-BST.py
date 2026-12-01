# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        self.prev=None
        self.mini=float('inf')
        def inorder(node):
            if not node:
                return 
            inorder(node.left)
            if self.prev is not None:
                self.mini=min(self.mini,node.val-self.prev)
            self.prev=node.val
            inorder(node.right)
        inorder(root)
        return self.mini

        current = root
        while current.left:
            current = current.left
        minimum = current.val
        current = root
        while current.right:
            current = current.right
        maximum = current.val

        return
        