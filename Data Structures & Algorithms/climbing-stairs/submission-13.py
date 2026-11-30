class Solution:
    def climbStairs(self, n: int) -> int:
        cache = [-1] * (n + 2)
        def dfs(i):
            if i > n:
                cache[i] = 0
                return cache[i]
            if i == n:
                cache[i] = 1
                return cache[i]
            
            if cache[i+1] == -1:
                cache[i+1] = dfs(i+1)
            if cache[i+2] == -1:
                cache[i+2] = dfs(i+2)
            
            cache[i] = cache[i+1]+cache[i+2]
            return cache[i]
        
        return dfs(0)