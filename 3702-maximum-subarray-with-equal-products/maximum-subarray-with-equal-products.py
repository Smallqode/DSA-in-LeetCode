class Solution:
    def maxLength(self, nums: List[int]) -> int:
        N = len(nums)
        best = 0
        for left in range(N):
            p = 1
            g = 0
            l = 1
            for right in range(left, N):
                p *= nums[right]
                g = gcd(g, nums[right])
                l = lcm(l, nums[right])
                if p == g * l:
                    best = max(best, right - left + 1)
        return best