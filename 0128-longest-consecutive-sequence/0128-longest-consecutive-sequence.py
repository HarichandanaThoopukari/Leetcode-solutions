class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        arr=set(nums)
        m=0
        for i in arr:
            if i-1 not in arr:
                ct=1
                while i+ct in arr:
                    ct+=1
                m=max(m,ct)
        return m
                
            