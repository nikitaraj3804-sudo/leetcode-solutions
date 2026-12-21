class Solution(object):
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        n=len(temperatures)
        ans=[0]*n
        hottest=0

        for i in range(n-1,-1,-1):
            currtemp=temperatures[i]
            if currtemp>=hottest:
                hottest=currtemp
                continue
            days=1
            while temperatures[i+days]<=currtemp:
                days += ans[i+days]
            ans[i]=days

        return ans          