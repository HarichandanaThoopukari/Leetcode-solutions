class Solution(object):
    def numRescueBoats(self, people, limit):
        """
        :type people: List[int]
        :type limit: int
        :rtype: int
        """
        people.sort()
        ct=0
        l=0
        r=len(people)-1
        while l<=r:
            if people[l]+people[r]<=limit:               
                l+=1               
            ct+=1
            r-=1
            
        return ct
        