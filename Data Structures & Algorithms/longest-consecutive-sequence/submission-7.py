class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        starter = set()
        n = len(nums)
        length = 0

        for i in nums:
            if i - 1 in nums:
                continue
            else:
                starter.add(i)
        for i in starter:
            current_length = 1
            while i+1 in nums:
                current_length +=1
                i +=1
            length = max(length, current_length)
        return length