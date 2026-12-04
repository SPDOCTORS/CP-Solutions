# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def recoverTree(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        first=last=middle=prev=None
        def inorder(node):
            nonlocal first, middle, last, prev
            if not node:
                return
            inorder(node.left)
            if prev and prev.val > node.val:
                if not first:
                    first = prev
                    middle = node
                else:
                    last = node
            prev = node
            inorder(node.right)
        inorder(root)
        if first and last:
            first.val, last.val = last.val, first.val
        else:
            first.val, middle.val = middle.val, first.val

        