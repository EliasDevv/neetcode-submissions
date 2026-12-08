class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set()
        rows, cols = len(grid), len(grid[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def dfs(row,col):
            if row < 0 or row >= rows or col < 0 or col >= cols:
                return
            if grid[row][col] == "0":
                return
            if (row, col) in visited:
                return

            visited.add((row,col))
            for dr, dc in directions:
                dfs(row+dr,col+dc)

        islands = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and (i,j) not in visited:
                    islands += 1
                    dfs(i,j)

        return islands



        
            