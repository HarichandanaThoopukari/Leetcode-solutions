class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        s1=[]
        s2=[]
        n=0
        res=""
        for i in s:
            if i.isdigit():
                n=n*10+int(i)
                
            elif i=="[":
               s1.append(n)             
               s2.append(res)
               n=0  
               res=''

            elif i==']':              
                r=s1.pop()
                p=s2.pop()
                res=p+r*res
            else:
                 res+=i
        return res
            
                
        