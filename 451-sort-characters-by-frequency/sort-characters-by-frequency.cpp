class Solution {
public:
    string frequencySort(string s) {
        int n=s.size();
        unordered_map<char,int>mp;
        for(int i=0;i<n;i++){
            mp[s[i]]++;
        }
        int maxfreq=0;
        for(auto &p:mp){
            maxfreq=max(maxfreq,p.second);
        }
        vector<vector<char>>buckets(maxfreq+1);
        for(auto&p:mp){
            buckets[p.second].push_back(p.first);
        }
        string ans="";
        for(int f=maxfreq;f>=1;f--){
            for(char c: buckets[f]){
        ans.append(f,c);
        }}
        return ans;
    }
};