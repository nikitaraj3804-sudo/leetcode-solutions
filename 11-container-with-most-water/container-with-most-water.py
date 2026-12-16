class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        x=len(height)
        l,r=0,x-1
        maxwater=0
        while(l<r):
            width=r-l
            currheight=min(height[l],height[r])
            area=width*currheight

            maxwater=max(area,maxwater)

            if(height[l]<height[r]):
                l += 1
            else:
                r -= 1  

        return maxwater          