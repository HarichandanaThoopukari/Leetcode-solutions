class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        b=[0]*3
        res=[]
        k=0
        for i in nums:
            b[i]+=1
        for i in range(0,len(b)):
            while b[i]>0:
                
                b[i]-=1
                nums[k]=i
                k+=1
        return nums

        