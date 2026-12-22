class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq={}
        for i in s:
            freq[i]=freq.get(i,0)+1
        
        ct=0
        while len(freq)>k:
            i=min(freq,key=freq.get)
            ct+=freq[i]
            del freq[i]

        return ct


        
     

        