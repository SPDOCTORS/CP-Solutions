# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        smallest = None
        count = 0
        def inorder(node):
            nonlocal count, smallest
            if node is None or smallest is not None:
                return
            inorder(node.left)
            count += 1
            if count == k:
                smallest = node.val
                return
            inorder(node.right)
        inorder(root)
        return smallest
        