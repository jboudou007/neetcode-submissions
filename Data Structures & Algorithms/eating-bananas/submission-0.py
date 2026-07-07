class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def can_eat(k):
            hrs = 0
            for pile in piles:
                hrs += (pile + k - 1) // k
            return hrs <= h

        left = 1
        right = max(piles) 

        while left < right:
            mid = (left + right) // 2
            if can_eat(mid):
                right = mid
            else:
                left = mid + 1

        return left             



        