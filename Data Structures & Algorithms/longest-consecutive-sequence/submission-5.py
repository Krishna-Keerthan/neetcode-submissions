class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        num_set = set(nums)
        longest = 1
        for num in num_set:
            if num - 1 not in num_set:
                curr = num
                count = 1
                while curr + 1 in num_set:
                    curr += 1
                    count += 1
                longest = max(count, longest)
        return longest