class Solution(object):
    def findSmallestSetOfVertices(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        ind=[0]*(n)
        outd=[0]*(n)
        ans=[]
        for a,b in edges:
            ind[b]+=1
            outd[a]+=1
        for i in range(n):
            if ind[i]==0:
                ans.append(i)
        return ans

        