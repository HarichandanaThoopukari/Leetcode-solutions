# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def rangeSumBST(self, root, low, high):
        """
        :type root: Optional[TreeNode]
        :type low: int
        :type high: int
        :rtype: int
        """
        s=0
        if root is None:
            return 0
        if low<=root.val<=high:
            s+=root.val
        l=self.rangeSumBST(root.left,low,high)
        r=self.rangeSumBST(root.right,low,high)
        if low<=root.val:
            s+=l
        if root.val<=root.val:
            s+=r
        return s

        