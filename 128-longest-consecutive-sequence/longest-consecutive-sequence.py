class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
    #    if not nums:
    #        return 0
    #    n=len(nums)
    #    longest=1
    #    largest=float('inf')
    #    nums.sort()

    #    for i in nums:
    #        if i-1==largest:
    #            cnt += 1
    #            largest = i
    #        elif i!= largest:
    #            cnt=1
    #            largest=i
    #        longest=max(longest,cnt)

    #  return longest            
        num_set = set(nums)
        longest = 0

        for num in num_set:
            # Only start counting at the beginning of a sequence
            if num - 1 not in num_set:
                length = 1
                while num + length in num_set:
                    length += 1
                longest = max(longest, length)

        return longest