class Solution:
    def rob(self, nums: List[int]) -> int:
        def memoHelper(i: int, memo: dict) -> int:
            if i >= len(nums):
                return 0
            if i in memo:
                return memo[i]
            
            takeIt = memoHelper(i+2, memo)
            notTakeIt = memoHelper(i+1, memo)

            memo[i] = max(takeIt + nums[i], notTakeIt)

            return memo[i]
        
        dp = [0]*(len(nums)+2)
        for i in range(len(nums)):
            takeIt = nums[i] + dp[i+2-2]
            notTakeIt = dp[i+2-1]
            dp[i+2] = max(takeIt, notTakeIt)

        print(dp)
        return dp[-1]
        # return memoHelper(0, {})