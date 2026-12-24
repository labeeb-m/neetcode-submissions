class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_arr = [1 for _ in range(len(nums))]
        suffix_arr = [1 for _ in range(len(nums))]

        for i in range(len(nums) - 1):
            prefix_arr[i + 1] = prefix_arr[i] * nums[i]

        for i in range(len(nums) - 1, 0, -1):
            suffix_arr[i - 1] = suffix_arr[i] * nums[i]

        res = [1 for _ in range(len(nums))]
        for i in range(len(res)):
            res[i] = prefix_arr[i] * suffix_arr[i]

        return res
            
