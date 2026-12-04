class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [1] * n
        left = [1] * n
        right = [1] * n


        left[0] = nums[0]
        for i in range(1, n):
            left[i] = nums[i] * left[i-1]
        
        right[len(nums)-1] = nums[n-1]
        for i in range(n - 2, -1, -1):
            right[i] = nums[i] * right[i+1]

        for i in range(n):
            if i == 0:
                output[i] = right[i+1]
            elif i == n - 1:
                output[i] = left[n -2]
            else:
                output[i] = left[i-1]*right[i+1]
        return output