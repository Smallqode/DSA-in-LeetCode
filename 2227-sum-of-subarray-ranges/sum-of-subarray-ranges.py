class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        total = 0
        for i in range(n):
            smallest = nums[i]
            largest = nums[i]
            for j in range(i + 1, n):
                smallest = min(nums[j], smallest)
                largest = max(nums[j], largest)
                total += largest - smallest
        return total