class Solution:
    def findMin(self, nums: List[int]) -> int:
        if nums[0] < nums[-1]:
            return nums[0]
    
        min_num = nums[0]    
        l, r = 0, len(nums) - 1

        while l < r:
            mid = (l + r) // 2

            if nums[mid] >= nums[l]:
                l = mid + 1
                min_num = min(min_num, nums[l])
            elif nums[mid] < nums[l]:
                r = mid - 1
                min_num = min(min_num, nums[mid])

        return min_num
