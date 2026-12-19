class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        n=len(nums)
        currsum=0
        for i in range(k):
            currsum += nums[i]
        maxsum=currsum
        for i in range(k,n):
            currsum+=nums[i]-nums[i-k]
            maxsum=max(maxsum,currsum)

        return maxsum / float(k)        
