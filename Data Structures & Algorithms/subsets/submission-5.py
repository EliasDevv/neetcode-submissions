class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        solution = [[]]

        for i in range(len(nums)):
            for j in range(len(solution)):
                solution.append(solution[j] + [nums[i]])
        return solution