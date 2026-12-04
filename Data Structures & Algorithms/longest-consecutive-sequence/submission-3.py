class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        starter = set()
        sequence = set(nums)
        length = 0

        for num in sequence:
            if num-1 not in sequence:
                starter.add(num)

        for start in starter:
            current = start
            current_length = 1

            while current + current_length in sequence:
                current_length += 1
            length = max(length,current_length)
        return length
