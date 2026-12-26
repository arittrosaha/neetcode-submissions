class Solution:
    def climbStairs(self, n: int) -> int:
        def memoHelper(n: int, memo: Optional[dict]={}) -> int:
            if n == 0:
                return 1
            if n < 0:
                return 0
            if n in memo:
                return memo[n]
            
            twoStep = memoHelper(n-2, memo)
            oneStep = memoHelper(n-1, memo)

            memo[n] = twoStep + oneStep
            return memo[n]
        
        return memoHelper(n)