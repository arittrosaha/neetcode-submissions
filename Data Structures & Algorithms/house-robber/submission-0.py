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
        return memoHelper(0, {})