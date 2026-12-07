class Solution(object):
    def maximum69Number (self, num):
        """
        :type num: int
        :rtype: int
        """
        res=list(str(num))
        mx=num

        for i in range(len(res)):
            if res[i]=="6":
                temp=res[:]
                temp[i]="9"
                ans=int("".join(temp))
                mx=max(mx,ans)

        return mx

        

        

        
        