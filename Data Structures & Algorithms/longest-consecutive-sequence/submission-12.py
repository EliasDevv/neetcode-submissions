class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        starters = set()
        max_ = 0
        nums = set(nums)

        for num in nums:
            if num - 1 in nums:
                continue
            starters.add(num)

        for starter in starters:
            count = 0

            while starter in nums:
                count +=1
                starter += 1
            max_ = max(max_,count)
        return max_