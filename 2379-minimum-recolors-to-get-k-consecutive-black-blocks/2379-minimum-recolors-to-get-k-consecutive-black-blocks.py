class Solution(object):
    def minimumRecolors(self, blocks, k):
        """
        :type blocks: str
        :type k: int
        :rtype: int
        """


        ct=0
        ans=float('inf')

        for i in range(k):
            if blocks[i]=='W':
                ct+=1
        ans=ct

        for i in range(k,len(blocks)):
            if blocks[i-k]=='W':
                ct-=1
            if blocks[i]=='W':
                ct+=1

            ans=min(ans,ct)
        return ans

        
               


        