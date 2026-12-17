class Solution(object):
    def validPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        n=len(s)
        st,end=0,n-1
        while(st<end):
            if s[st]!=s[end]:
                return (self.isAlphanumeric(s,st+1,end) or self.isAlphanumeric(s,st,end-1))
            st += 1
            end -= 1
        return True


    def isAlphanumeric(self,s,st,end):
        while(st<end):
            if s[st]!=s[end]:
                return False
            st += 1
            end -= 1
        return True

                

        