class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
       /* int n=nums.size();
        int cnt=0;
        int longest=1;
        int largest=INT_MIN;
        sort(nums.begin(),nums.end());
        if(nums.size()==0) return 0;
        for(int i=0;i<n;i++){
            if(nums[i]-1==largest){
                cnt++;
                largest=nums[i];
            }
            else if(nums[i]!=largest){
                cnt=1;
                largest=nums[i];
            }
            longest=max(longest,cnt);
        }
       return longest;
       */
       unordered_set<int>st(nums.begin(),nums.end());
       int longest=0;
       for(int i:st){
        if(st.count(i-1)) continue;
        int current=i;
        int length=1;
        while(st.count(current+1)){
            current++;
            length++;
        }
        longest=max(longest,length);
       }
       return longest;
    }
};