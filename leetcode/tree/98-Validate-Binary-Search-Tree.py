# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def vali(node,mini,maxi):
            if not node:
                return True
            if not(node.val>mini and node.val<maxi):
                return False
            return vali(node.left,mini,node.val) and vali(node.right,node.val,maxi)
        return vali(root,float('-inf'),float('inf'))
        