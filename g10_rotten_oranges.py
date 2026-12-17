'''
grid = [
        [2,1,1],
        [1,1,0],
        [0,1,1]
     ]
'''
# Rotting Oranges: find the minutes until no fresh orange is left.
# Cell values: 0 = empty, 1 = fresh, 2 = rotten.
# Approach: multi-source BFS starting from every rotten orange at once.
# Time O(n*m), space O(n*m).
from collections import deque

class FindTimeToRottAllTheOranges:

    def orangesRotting(self,grid):
        n, m = len(grid), len(grid[0])
        # Queue holds (row, col, minute the orange became rotten)
        q = deque()
        # Marks rotten cells, so the input grid is not modified
        vis = [[0] * m for _ in range(n)]
        # Number of fresh oranges at the start
        cnt_fresh = 0

        # Queue all rotten oranges and count the fresh ones
        for i in range(n):
            for j in range(m):
                if grid[i][j] == 2:
                    q.append((i,j,0))
                    vis[i][j] = 2
                if grid[i][j] == 1:
                    cnt_fresh += 1

        # Latest minute at which any orange rotted
        tm = 0
        # Row and column offsets: up, right, down, left
        drow = [-1, 0, 1, 0]
        dcol = [0, 1, 0, -1]
        # Number of fresh oranges rotted by the BFS
        cnt = 0

        # Process oranges in the order they rotted
        while q:
            r, c, t = q.popleft()
            tm = max(tm,t)
            # Check the four neighbours
            for i in range(4):
                nr, nc = r + drow[i], c + dcol[i] 
                # Spread only to in-bounds fresh oranges not yet rotted
                if ( 0 <= nr < n and 0 <= nc < m and vis[nr][nc] == 0 and grid[nr][nc] == 1):
                    q.append((nr,nc,t+1))
                    vis[nr][nc] = 2
                    cnt += 1

        # If some fresh orange was never reached, it is impossible
        return tm if cnt == cnt_fresh else -1

grid = [
        [2,1,1],
        [1,1,0],
        [0,1,1]
     ]

print(FindTimeToRottAllTheOranges().orangesRotting(grid))