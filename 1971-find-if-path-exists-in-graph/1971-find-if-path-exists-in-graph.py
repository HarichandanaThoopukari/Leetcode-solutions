from collections import deque
class Solution(object):
    def validPath(self, n, edges, source, destination):
        """
        :type n: int
        :type edges: List[List[int]]
        :type source: int
        :type destination: int
        :rtype: bool

        """
        graph={}
        for i in range(n):
            graph[i]=[]
        for v1,v2 in edges:
            graph[v1].append(v2)
            graph[v2].append(v1)
        
        queue=deque()
        visited=set()
        queue.append(source)
        visited.add(source)
        while queue:
            data=queue.popleft()
            if data==destination:
                return True
            for i in graph[data]:
                if i not in visited:
                    queue.append(i)
                    visited.add(i)
        return False
           