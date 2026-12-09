class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        nSet = set(nums)

        for i in nSet:
            if (i - 1) not in nSet:
                length = 1
                while (i + length) in nSet:
                    length += 1
                longest = max(length, longest)
        return longest
