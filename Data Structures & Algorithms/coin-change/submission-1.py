class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        def memoHelper(amount, memo: dict) -> int:
            if amount < 0:
                return -1
            if amount == 0:
                return 0

            if str(amount) in memo:
                return memo[str(amount)]

            counts = []
            for coin in coins:
                count = memoHelper(amount-coin, memo)
                if count != -1:
                    counts.append(count)
            if len(counts):
                memo[str(amount)] = min(counts) + 1
            else:
                memo[str(amount)] = -1
            return memo[str(amount)]
        
        count = memoHelper(amount, {})
        # if not count:
        #     return -1
        return count
