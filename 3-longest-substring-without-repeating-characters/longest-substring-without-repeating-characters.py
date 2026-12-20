class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        ans=[-1]*256
        n=len(s)
        maxlen=0
        left=0

        for i in range(n):
            c=ord(s[i])
            if ans[c]>=left:
                left=ans[c]+1
            ans[c]=i
            maxlen=max(maxlen,i-left+1)  
        return maxlen  