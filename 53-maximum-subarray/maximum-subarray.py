class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        maxsum=float('-inf')
        currsum=0
        for i in range(n):
            currsum += nums[i]
            maxsum=max(currsum,maxsum)
            if currsum < 0:
                currsum=0

        return maxsum        