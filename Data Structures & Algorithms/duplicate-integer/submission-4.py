class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        inside = set()

        for i in range(len(nums)):
            if nums[i] in inside:
                return True
            else:
                inside.add(nums[i])
        return False