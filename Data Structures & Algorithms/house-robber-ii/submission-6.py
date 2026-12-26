class Solution:
    def rob(self, nums: List[int]) -> int:
        dp1 = [None] * (len(nums) - 1)
        dp2 = [None] * len(nums)

        if len(nums) == 1:
            return max(nums)

        def recurse1(i, n):
            if i >= n:
                return 0
            
            if dp1[i]:
                return dp1[i]

            dp1[i] = nums[i] + max(recurse1(i + 2, n), 
                                    recurse1(i + 3, n))
            return dp1[i]

        def recurse2(i, n):
            if i >= n:
                return 0
            
            if dp2[i]:
                return dp2[i]

            dp2[i] = nums[i] + max(recurse2(i + 2, n), 
                                    recurse2(i + 3, n))
            return dp2[i]

        return max(recurse1(0, (len(nums) - 1)), 
                    recurse2(1, len(nums)), 
                    recurse2(2, len(nums)))
