class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        fl=float("-inf")
        sl=float("-inf")
        fs=float("inf")
        ss=float("inf")

        for i in nums:
            if i>=fl:
                sl=fl
                fl=i
            elif i>sl:
                sl=i

            if i<=fs:
                ss=fs
                fs=i
            elif i<ss:
                ss=i

        m=max(abs(fl*sl),abs(fs*ss),abs(fl*fs))
        return m*10**5