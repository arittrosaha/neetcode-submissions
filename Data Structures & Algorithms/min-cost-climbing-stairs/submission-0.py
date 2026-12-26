class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        def memoHelper(i: int, memo: Optional[Dict]={}) -> int:
            if i == len(cost):
                return 0
            if i > len(cost):
                return float("inf")
            if i in memo:
                return memo[i]
            
            one = memoHelper(i+1, memo)
            two = memoHelper(i+2, memo)

            memo[i] = min(one, two) + cost[i]

            return memo[i]
        memo = {}
        return min(memoHelper(0, memo), memoHelper(1, memo))