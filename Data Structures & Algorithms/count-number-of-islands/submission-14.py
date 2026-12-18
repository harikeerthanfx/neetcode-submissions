class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        rows = len(grid)
        cols = len(grid[0])
        dirs = {(0,1),(0,-1),(1,0),(-1,0)}
        visited = set()
        count = 0

        def dfs(i,j):
            visited.add((i,j))

            for r, c in dirs:
                R = i + r
                C = j + c
                if 0 <= R < rows and 0 <= C < cols and grid[R][C] == "1" and (R,C) not in visited :
                    dfs(R,C)

        print(rows)
        print(cols)
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "1" and (i,j) not in visited:
                    count += 1
                    print("running")
                    dfs(i,j)
        
        return count

