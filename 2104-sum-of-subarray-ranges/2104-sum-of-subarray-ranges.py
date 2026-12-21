class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        s=0
        for i in range(len(nums)):
            maxi=nums[i]
            mini=nums[i]

            for j in range(i+1,len(nums)):
                maxi=max(maxi,nums[j])
                mini=min(mini,nums[j])
                s+=maxi-mini

        return s