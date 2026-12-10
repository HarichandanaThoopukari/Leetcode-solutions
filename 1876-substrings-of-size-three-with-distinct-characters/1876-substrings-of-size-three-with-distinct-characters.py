class Solution(object):
    def countGoodSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        l=0
        
        ct=0
        d=set()
        for r in range(len(s)):
            while s[r] in d:
                d.remove(s[l])
                l+=1
             
            d.add(s[r])
            if r-l+1==3:
                ct+=1
                d.remove(s[l])
                l+=1
            
        return ct

        
