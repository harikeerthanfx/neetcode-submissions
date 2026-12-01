class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]
        def solve(start, end):
            dp = [-1] * (len(nums))

            def dfs(i):

                if i > end:
                    return 0

                if dp[i] != -1:
                    return dp[i]

                dp[i] = max(nums[i] + dfs(i+2), dfs(i+1))
                return dp[i]
            
            return dfs(start)
        
        print(solve(0,len(nums)-2))
        print(solve(1,len(nums)-1))
        return max(solve(0,len(nums)-2), solve(1,len(nums)-1))