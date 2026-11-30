class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [-1] * len(cost)
        
        def dfs(i):
            if i == n-1 or i == n-2:
                dp[i] = cost[i]
                return cost[i]
            if dp[i] != -1:
                return dp[i]
            
            dp[i] = min(cost[i] + dfs(i+1), cost[i] + dfs(i+2))
            return dp[i]

        return min(dfs(0),dfs(1))
    
