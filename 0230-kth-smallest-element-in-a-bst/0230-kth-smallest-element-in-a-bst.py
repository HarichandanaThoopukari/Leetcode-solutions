class Solution(object):
    def kthSmallest(self,root,k):
        self.ct=0
        self.ans=0
        def kl(node):
            if node is None:
                return
            kl(node.left)
            self.ct+=1
            if self.ct==k:
                self.ans=node.val
                return
            kl(node.right)
        kl(root)
        return self.ans