import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        k = max(piles)
        l, r = 1, k
        min_k = k

        while l <= r:
            mid = (l + r) // 2
            k = mid
            hours = 0

            for pile in piles:
                hours = hours + math.ceil(pile/k) 

            if hours > h:
                l = mid + 1
            else:
                r = mid - 1
                min_k = min(min_k, k)
        
        return min_k

