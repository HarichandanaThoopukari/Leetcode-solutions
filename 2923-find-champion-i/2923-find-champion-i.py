class Solution(object):
    def findChampion(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        n=len(grid)
        for i in range(len(grid)):
            if sum(grid[i])==n-1:
                return i
        