"""
Alice and Bob continue their games with piles of stones. There are a number of piles
arranged in a row, and each pile has a positive integer number of stones piles[i]. The 
objective of the game is to end with the most stones.

Alice and Bob take turns, with Alice starting first.

On each player's turn, that player can take all the stones in the first X remaining piles,
where 1 <= X <= 2M. Then, we set M = max(M, X). Initially, M = 1.

The game continues until all the stones have been taken.

Assuming Alice and Bob play optimally, return the maximum number of stones Alice can get.

--------------------------------------------------------------------------------------------
Example 1:
Input: piles = [1, 2, 3, 4, 5, 100]
Output: 104

Explanation:

If Alice takes one pile at the beginning:
Alice = 1, M = 1
Remaining = [2, 3, 4, 5, 100]

Bob can take up to 2 piles. To play optimally, Bob takes 1 pile:
Bob = 2
Remaining = [3, 4, 5, 100]

Alice's turn (M = 1), she can take up to 2 piles.
Alice takes [3, 4]:
Alice = 1 + 3 + 4 = 8
Remaining = [5, 100]

Bob takes one pile:
Bob = 2 + 5
Remaining = [100]

Alice takes the last pile:
Alice = 8 + 100 = 108

However, Bob will always try to minimize Alice’s total.
With optimal play from both sides, Alice cannot get all large combinations freely.

Best optimal strategy ensures Alice collects:
Alice = 104

Thus, the maximum stones Alice can get is 104.

--------------------------------------------------------------------------------------------
Example 2:

Input: piles = [2,7,9,4,4]

Output: 10

Explanation:

If Alice takes one pile at the beginning, Bob takes two piles, then Alice takes 2 piles again. Alice can get 2 + 4 + 4 = 10 stones in total.
If Alice takes two piles at the beginning, then Bob can take all three piles left. In this case, Alice get 2 + 7 = 9 stones in total.
So we return 10 since it's larger.
"""

class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        l = len(piles)
        memo = [[0]*l for _ in range(l)]
        suffix_sum = piles[:]
        for i in range(l-2, -1, -1):
            suffix_sum[i] += suffix_sum[i+1]

        def max_stone(curr_index: int, max_till_now: int):
            if curr_index+2*max_till_now >= len(suffix_sum):
                return suffix_sum[curr_index]
            if memo[curr_index][max_till_now] > 0:
                return memo[curr_index][max_till_now]
            
            res = float('inf')
            for X in range(1, 2*max_till_now+1):
                res = min(res, max_stone(curr_index+X, max(max_till_now, X)))
            
            memo[curr_index][max_till_now] = suffix_sum[curr_index]-res
            return memo[curr_index][max_till_now]
        return max_stone(0, 1)
        
