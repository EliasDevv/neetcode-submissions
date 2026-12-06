class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        solution = []


        for i in range(n):
            if i > 0 and nums[i-1] == nums[i]:
                continue

            l,r = i+1,n-1
            while l < r:
                if nums[l]+nums[r] == -nums[i]:
                    solution.append([nums[l], nums[r], nums[i]])

                    while l < r and nums[l] == nums[l+1]:
                        l +=1
                    while l < r and nums[r] == nums[r-1]:
                        r -= 1
                    l+=1
                    r-=1
                elif nums[l]+nums[r] > -nums[i]:
                    r -= 1
                else:
                    l +=1

        return solution