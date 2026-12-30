class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        d={}
        for i in arr:
            d[i]=d.get(i,0)+1
        for i in arr:
            if d[i]==1:
                k-=1
                if k==0:
                    return i
        return ""
        '''
        ans=[]
        for i in arr:
            if arr.count(i)==1:
                ans.append(i)
        if len(ans)<k:
            return ""
        else:
            return ans[k-1]'''
        
     