class Solution(object):
    def duplicateNumbersXOR(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        freq={}
        ct=0
        for i in nums:
            freq[i]=freq.get(i,0)+1
        for i in freq:
            if freq[i]==2:
                ct^=i
        
        return ct
       