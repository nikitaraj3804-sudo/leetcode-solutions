class Solution {
public:
    bool containsDuplicate(vector<int>& nums) {
/* brute-force        
        int n=nums.size();
        for(int i=0;i<=n;i++){
            for(int j=i+1;j<n;j++){
                if(nums[i]==nums[j]){
                return true;}}}
        return false;
*/
/* optimal(o{nlogn})
   sort(nums.begin(),nums.end());
   int n=nums.size();
   for(int i=1;i<n;i++){
    if(nums[i]==nums[i-1])
      return true;
   }
   return false;
*/
// optimal(o{n})
   unordered_set<int>ans;
   for(int i=0;i<nums.size();i++){
    if(ans.count(nums[i])){
        return true;
    }
    ans.insert(nums[i]);
   }
   return false;
}};