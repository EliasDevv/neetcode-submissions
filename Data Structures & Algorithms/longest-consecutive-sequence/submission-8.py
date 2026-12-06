class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        length = 0

        for i in nums:
            if i - 1 not in nums:
                current_length = 1

                while i + current_length in nums:
                    current_length += 1

                length = max(length, current_length)

        return length