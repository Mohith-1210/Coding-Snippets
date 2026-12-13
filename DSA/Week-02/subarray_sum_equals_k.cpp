// Problem: Subarray Sum Equals K
// Link: https://leetcode.com/problems/subarray-sum-equals-k
// Pattern: Hash Map
// Time: O(n)   Space: O(n)

class Solution {
public:
    int subarraySum(vector<int>& nums, int k) {
        unordered_map<int, int> mp;
        int ans=0;
        int total=0;
        mp[0]=1;
        for (int num : nums){
            total+=num;
            if(mp.find(total-k)!=mp.end()){
                ans+=mp[total-k];
            }
            mp[total]++;
        }
        return ans;
    }
};      