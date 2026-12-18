class Solution(object):
    def destCity(self, paths):
        """
        :type paths: List[List[str]]
        :rtype: str
        """
        s=[]
        for edge in paths:
            s.append(edge[0])           
        for path in paths:
            if path[1] not in s:
                return path[1]

        