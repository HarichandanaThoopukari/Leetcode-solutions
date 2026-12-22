class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: bool
        """
        graph={}
        for i in range(numCourses):
            graph[i]=[]
        for u,v in prerequisites:
            graph[v].append(u)
        def topological(prerequisites):
            d={u:0 for u in graph}
            for u in graph:
                for v in graph[u]:
                    d[v]+=1
            q=[]
            for i in d:
                if d[i]==0:
                    q.append(i)
            ans=[]
            while q:
                data=q.pop(0)
                ans.append(data)
                for i in graph[data]:
                    d[i]-=1
                    if d[i]==0:
                        q.append(i)

            return len(ans)==numCourses
        return topological(prerequisites)
   