class Solution(object):
    def maxLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def gcd(a,b):
            while b:
                a,b=b,a%b
            return a

        def lcm(a,b):
            return (a*b)//gcd(a,b)
        n=len(nums)
        res=0
        for i in range(n):
            p=1
            g=0
            l=1
            for j in range(i,n):
                p*=nums[j]
                g=gcd(g,nums[j])
                l=lcm(l,nums[j])
                if p==g*l:
                    res=max(res,j-i+1)
        return res















        """
        def gcd(a,b):
            while b:
                a,b=b,a%b
            return a
        ans=nums[0]
        for num in nums[1:]:
            ans=gcd(ans,num)
        ct=0
        res=0
        i=1
        for num in range(len(nums)):
            if nums[num]%i:
                ct+=1
            i+=1
            if ct==len(nums):
                res=max(res,i)
        return ans*res"""


        

        
        
        
        