class Solution {
public:
    int maxArea(vector<int>& height) {
        int l=0,r=height.size()-1;
        int maxwater=0;
        while(l<r){
            int width=r-l;
            int currheight=min(height[l],height[r]);
            int area=width* currheight;
            maxwater=max(area,maxwater);
            if(height[l]<height[r]){
                l++;
            }
            else{
                r--;
            }
        }
        return maxwater;
    }
};