# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        output = []
        self.rec(root, output)
        return output
    def rec(self, root, output):
        if root == None:
            return
        self.rec(root.left, output)
        self.rec(root.right,output)
        output.append(root.val)
        