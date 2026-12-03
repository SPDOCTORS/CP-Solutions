# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        i=0
        def build(low,high):
            nonlocal i
            if i==len(preorder) or not(low<preorder[i]<high):
                return None
            root=TreeNode(preorder[i])
            i+=1
            root.left=build(low,root.val)
            root.right=build(root.val,high)
            return root
        return build(float('-inf'),float('inf'))
        