class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        d={}
        for u,v in edges:
            d[u]=d.get(u,0)+1
            d[v]=d.get(v,0)+1
        m=0
        ans=0
        for i in d:
            if d[i]>m:
                m=d[i]
                ans=i
        return ans
