// Problem: Group Anagrams
// Link: https://leetcode.com/problems/group-anagrams
// Pattern: hash map
// Time: O(n * m)   Space: O(n * m)

class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        unordered_map <string, vector<string>> mp;
        vector<vector<string>> ans;

        for (string str : strs){
            vector<int> freq(26,0);
            for(int i=0; i<str.size(); i++){
                freq[str[i]-'a']++;
            }
            string key="";
            for(int i=0; i<26; i++){
                key += to_string(freq[i]) + " ";
            }
            mp[key].push_back(str);
        }
        for(auto &it:mp){
            ans.push_back(it.second);
        }
        return ans;
    }
};