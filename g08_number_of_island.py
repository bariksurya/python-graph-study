'''
grid = 2D matrix provided, found the number of island - no of connected nodeds

'''
from collections import deque

class FindNumberOfIsland :

    def number_of_island(self,grid):

        n,m = len(grid), len(grid[0])
        vis = [[0]*m for _ in range(n)]

        cnt = 0

        for row in range(n):
            for col in range(m):
                # to find first starting node which one is unvisited
                if vis[row][col] == 0 and grid[row][col] == '1':
                    cnt += 1
                    self.bfs(row,col,vis,grid,n,m)
        return cnt

    def bfs(self,ro,co,vis,grid,n,m):
        vis[ro][co] = 1
        q = deque([(ro,co)])

        while q:
            row,col = q.popleft()

            for delrow in range(-1,2):
                for delcol in range(-1,2):
                    nrow, ncol = row+delrow , col+delcol
                    if (0<=nrow<n and 0<=ncol<m and grid[nrow][ncol] == '1' and vis[nrow][ncol] == 0):
                        vis[nrow][ncol] = 1
                        q.append([nrow,ncol])

grid = [
    ['0','1','1','0'],
    ['0','1','1','0'],
    ['0','0','1','0'],
    ['0','0','0','0'],
    ['1','1','1','0']
]

print(FindNumberOfIsland().number_of_island(grid))
