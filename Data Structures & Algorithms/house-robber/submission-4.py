class Solution:
    def rob(self, nums: List[int]) -> int:
        # [1,9,7,3,6], 14, 12, 15
        # dp_arr = [None] * len(nums)

        # def recurse(arr, i, total):
        #     if i >= len(nums):
        #         return total
            
        #     if dp_arr[i]:
        #         return dp_arr[i]
            
        #     res1 = recurse(arr, i + 2, total + nums[i])
        #     res2 = recurse(arr, i + 3, total + nums[i])

        #     dp_arr[i] = max(res1, res2)
        #     return dp_arr[i]
        
        # res1 = recurse(nums, 0, 0)
        # res2 = recurse(nums, 1, 0)
        
        # return max(dp_arr)

        dp = [None] * len(nums)

        def recurse(i):
            if i >= len(nums):
                return 0

            if dp[i] is not None:
                return dp[i]

            res1 = recurse(i + 2)
            res2 = recurse(i + 3)

            dp[i] = nums[i] + max(res1, res2)
            return dp[i]

        return max(recurse(0), recurse(1))