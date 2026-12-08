class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left = 0
        best = float('inf')
        ans = 0

        for i, x in enumerate(nums):
            left += x
            left_avg = left // (i + 1)

            right_count = n - i - 1
            right_avg = (total - left) // right_count if right_count else 0

            diff = abs(left_avg - right_avg)
            if diff < best:
                best = diff
                ans = i

        return ans