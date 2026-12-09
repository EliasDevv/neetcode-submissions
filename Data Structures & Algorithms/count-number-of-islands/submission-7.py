class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()
        directions  = [(1,0), (-1,0), (0,1), (0,-1)]
        islands = 0

        def dfs(row,col):
            if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[0]):
                return
            if grid[row][col] == "0":
                return
            if (row,col) in seen:
                return
            seen.add((row,col))
            for dr,dc in directions:
                dfs(row+dr,col+dc)
                

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1" and (row,col) not in seen:
                        islands += 1
                        dfs(row,col)
                        
        return islands
                    





