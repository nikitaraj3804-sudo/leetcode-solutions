class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
/*brute-force approach        
          vector<int>ans;
          int n=nums.size();      
          for(int i=0;i<n;i++){
          for(int j=i+1;j<n;j++){
          if(nums[i]+nums[j]==target){
                ans.push_back(i+1);
                ans.push_back(j+1);
                return ans;}}} 
                return ans;
*/
// optimal
           int i=0,j=numbers.size()-1;
           while(i<j){
            int sum = numbers[i] + numbers[j];
            if(sum==target){
                return{i+1,j+1};
            }
            else if(sum<target){
                i++;
            }
            else{
                j--;
            }
           }
           return{};
}};