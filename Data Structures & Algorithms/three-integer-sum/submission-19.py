class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        n = len(nums)
        solution = []

        l,r = 0,n-1

        for i in range(n):
            if i >= 1 and nums[i] == nums[i-1]:
                continue
            
            l,r = i+1, n-1
            while l < r:
                if nums[i] + nums[l] == -nums[r]:
                    solution.append([nums[i],nums[l], nums[r]])
                    l +=1
                    r -=1

                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    while l < r and nums[r] == nums[r+1]:
                        r -= 1
                elif nums[i] + nums[l] < -nums[r]:
                    l = l+1
                elif nums[i] + nums[l] > -nums[r]:
                    r = r-1
                
        return solution