class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        vector<int>ans(256,-1);
        int n=s.size();
        int maxlen=0;
        int left=0;
    for(int i=0;i<n;i++){
        if(ans[s[i]]>=left){
             left=ans[s[i]]+1;
        }
        ans[s[i]]=i;
        maxlen=max(maxlen,i-left+1);
        }
        return maxlen;
        
    }
};