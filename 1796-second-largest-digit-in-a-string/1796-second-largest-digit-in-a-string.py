class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        fl=-1
        sl=-1
        for i in s:
            if i.isdigit():
                i=int(i)
                if i>fl:
                   sl=fl
                   fl=i
                if i>sl and i!=fl:
                    sl=i
        return sl
        
     
