class Solution(object):
    def pivotIndex(self, nums):
        n = len(nums)
        total = sum(nums)
        lsum = 0

        for i in range(n):
            rsum = total - lsum - nums[i]

            if(lsum == rsum):
                return i

            lsum += nums[i]

        return -1
