class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)

        left = [1] * len(nums)
        left[0] = nums[0]
        for i in range(1, len(nums)):
            left[i] = nums[i] * left[i-1]
        
        right = [1] * len(nums)
        right[len(nums)-1] = nums[len(nums)-1]
        for i in range(len(nums) - 2, -1, -1):
            right[i] = nums[i] * right[i+1]

        for i in range(len(nums)):
            if i == 0:
                output[i] = right[i+1]
            elif i == len(nums) - 1:
                output[i] = left[len(nums) -2]
            else:
                output[i] = left[i-1]*right[i+1]
        return output