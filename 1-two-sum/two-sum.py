class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
#       ans=[]
#        n=len(nums)
#        for i in range(n):
#            for j in range(i+1, n):
#                if nums[i]+nums[j]==target:
#                  return [i,j]
        ans={}
        for i,num in enumerate(nums):
            complement=target-num
            if complement in ans:
                return [ans[complement],i]
            ans[num]=i                  