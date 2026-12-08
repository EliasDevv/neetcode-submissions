from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        directions = [(-1,0), (1,0), (0,-1), (0,1)]
        fresh = 0
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 2:
                    queue.append((row,col))
                if grid[row][col] == 1:
                    fresh += 1

        minute = 0
        while queue and fresh > 0:
            level = len(queue)

            for i in range(level):
                row,col = queue.popleft()
                for dr,dc in directions:
                    r = row + dr
                    c = col + dc
                    if not (0<=r<rows and 0 <=c<cols):
                        continue
                    if grid[r][c] != 1:
                        continue
                    grid[r][c] = 2
                    fresh -=1
                    queue.append((r,c))
            minute +=1
        if fresh > 0:
            return -1
        return minute








        