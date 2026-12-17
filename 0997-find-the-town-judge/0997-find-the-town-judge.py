class Solution(object):
    def findJudge(self, n, trust):
        """
        :type n: int
        :type trust: List[List[int]]
        :rtype: int
        """
      
        ct=[0]*(n+1)
        for a,b in trust:
            ct[a]-=1
            ct[b]+=1
        for i in range(1,n+1):
            if ct[i]==n-1:
                return i
        return -1
        


        
                
        
        