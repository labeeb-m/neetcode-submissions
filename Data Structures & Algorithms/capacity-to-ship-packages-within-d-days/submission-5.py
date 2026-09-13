class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        res = 0
        final_res = sum(weights)
        l, r = max(weights), sum(weights)
        [1,5,4,4,2,3]
        5,11
        m=8

        while l <= r:
            mid = (l + r) // 2
            res = mid
            capacity = 0
            ships = 1

            for w in weights:
                if capacity + w > res:
                    ships += 1
                    capacity = w
                else:
                    capacity += w

            if ships <= days:
                r = mid - 1
                final_res = min(final_res, res)
            else:
                l = mid + 1

        return final_res
