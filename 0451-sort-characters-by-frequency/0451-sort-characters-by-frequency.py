class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        freq={}
        for i in s:
            freq[i]=freq.get(i,0)+1
        l=sorted(freq,key=freq.get, reverse=True)
        res=""
        for i in l:
            res+=i*freq[i]
        return res

        

        