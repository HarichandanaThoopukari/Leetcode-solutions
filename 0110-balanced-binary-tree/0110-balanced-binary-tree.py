# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isBalanced(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        def height_check(node):
            if node is None:
                return 0
            lefth=height_check(node.left)
            if lefth==-1:
                return -1
            righth=height_check(node.right)
            if righth==-1:
                return -1
            if abs(lefth-righth)>1:
                return -1
            return max(lefth,righth)+1
        return height_check(root)!=-1
        