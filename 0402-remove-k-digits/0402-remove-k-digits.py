class Solution(object):
    def removeKdigits(self, num, k):
        """
        :type num: str
        :type k: int
        :rtype: str
        """
        stack=[]
        if len(num)<=k:
            return "0"
        for i in num:
            while stack and stack[-1]>i and k!=0:
                stack.pop()
                k-=1
            stack.append(i)
        while k>0:
            stack.pop()
            k-=1

        res="".join(stack).lstrip("0")
        if res:
            return res
        else:
            return "0"
        