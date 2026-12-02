# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        return self.solve(root,val)
    def solve(self,node,val):
        if node is None:
            return TreeNode(val)
        if val<node.val:
            node.left=self.solve(node.left,val)
        if val>node.val:
            node.right=self.solve(node.right,val)
        return node
        