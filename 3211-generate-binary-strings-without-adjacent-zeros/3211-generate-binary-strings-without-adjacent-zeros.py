class Solution(object):
    def validStrings(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        res=[]
        def gen(s=""):
            if len(s)==n:
                res.append(s)
                return
                     
            if s=="" or s[-1]!="0":
                gen(s+"0")
            gen(s+"1")
        gen()
        return res
        



        