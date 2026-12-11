class Solution(object):
    def minSubArrayLen(self, target, nums):
        n = len(nums)
        left = 0
        right = 0
        curr_sum = 0
        min_len = float('inf')

        while(right < n):
            curr_sum += nums[right]

            while(curr_sum >= target):
                count = right - left + 1
                min_len = min(min_len, count)
                curr_sum -= nums[left]
                left += 1

            right += 1

        if(min_len == float('inf')):
            return 0

        return min_len