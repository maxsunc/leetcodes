class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def minCoins(val):
            if val == 0:
                return 0
            if val in memo:
                return memo[val]
            
            minUsed = float('inf')
            for coin in coins:
                if val - coin >= 0:
                    res = minCoins(val - coin) # test what the minCoins is for each coin taken
                    minUsed = min(minUsed, res + 1)
            memo[val] = minUsed
            return minUsed

        
        result = minCoins(amount)
        return result if result != float('inf') else -1

            