from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions = [(1,0),(-1,0), (0,1),(0,-1)]
        maxArea,current_length = 0,0
        rows,cols = len(grid), len(grid[0])
        queue = deque()
        seen = set()

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1 and (row,col) not in seen:
                    queue.append((row,col))
                    seen.add((row,col))
                    current_length = 1
                while queue:
                    curr_row, curr_col = queue.popleft()
                    for dr, dc in directions:
                        r, c = curr_row + dr, curr_col + dc
                        if 0 <= r < rows and 0 <= c < cols:
                            if (r,c) in seen:
                                continue
                            if grid[r][c] == 0:
                                continue
                            if grid[r][c] == 1:
                                queue.append((r,c))
                                seen.add((r,c))
                                current_length += 1
                maxArea = max(current_length, maxArea)
        return maxArea
