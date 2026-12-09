# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root == None: return None

        def postorder(x):
            if x.left != None:
                postorder(x.left)
            if x.right != None:
                postorder(x.right)

            temp = x.right
            x.right = x.left
            x.left = temp

        postorder(root)
        return root
