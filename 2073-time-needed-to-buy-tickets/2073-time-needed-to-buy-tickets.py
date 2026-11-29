class Solution(object):
    def timeRequiredToBuy(self, tickets, k):
        """
        :type tickets: List[int]
        :type k: int
        :rtype: int
        """
        ct=0
        q=[]
        for i in range(len(tickets)):
            q.append(i)
        while q:
            cur=q.pop(0)
            tickets[cur]-=1
            ct+=1
            if tickets[cur]>0:
                q.append(cur)
            if tickets[cur]==0 and cur==k:
                return ct






        """"
        ct=0
        for i in range(len(tickets),-1,-1):
            tickents[i]-=1
            ct+=1
            if tickets[i]==0:
                break
                """
