class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if len(grid) == 0: return 0

        rows = len(grid)
        cols = len(grid[0])
        visited = set()

        def bfs(row,col):

            q = collections.deque()
            visited.add((row,col))
            q.append((row,col))
            count = 1

            dirs = {(0,1),(0,-1),(1,0),(-1,0)}

            while q:
                r, c = q.popleft()
                for dr,dc in dirs:
                    R = r + dr
                    C = c + dc

                    if 0<=R<rows and 0<=C<cols and grid[R][C] == 1 and (R,C) not in visited:
                        count += 1
                        q.append((R,C))
                        visited.add((R,C))
            
            return count
        
        area = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and (i,j) not in visited:
                    area = max(area,bfs(i,j))

        
        return area
