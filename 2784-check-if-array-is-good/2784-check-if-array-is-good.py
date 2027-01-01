class Solution(object):
    def isGood(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        n=len(nums)
        m=max(nums)
        if m+1!=n:
            return False
        if nums.count(m)==2:
            for i in range(1,m+1):
                if i not in nums:
                    return False
            return True
        return False

            
        