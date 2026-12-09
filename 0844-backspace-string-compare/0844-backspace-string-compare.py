class Solution(object):
    def backspaceCompare(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        s1=[]
        t1=[]
        for i in range(len(s)):
            if s[i]=="#":
                if s1:
                    s1.pop()
            else:
                s1.append(s[i])                                       
        for i in range(len(t)):
            if t[i]=="#":
                if t1:
                    t1.pop()
            else:
                t1.append(t[i])
        if s1==t1:
            return True
        else:
            return False

        