class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        visited = set()
        rows, cols = len(grid), len(grid[0])
        q = collections.deque()

        def makeItRot(r,c):
            if 0<=r<rows and 0<=c<cols and grid[r][c] == 1 and (r,c) not in visited:
                visited.add((r,c))
                q.append((r,c))
                grid[r][c] = 2
                return 1
            else:
                return 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i,j))
                    visited.add((i,j))
        
        time = 0
        while q:
            flag = 0
            for _ in range(len(q)):
                r, c = q.popleft()

                flag = max(flag,
                    makeItRot(r+1,c),
                    makeItRot(r-1,c),
                    makeItRot(r,c+1),
                    makeItRot(r,c-1)
                )
            if flag:
                time += 1
        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1 and (i,j) not in visited:
                    return -1

        return time
