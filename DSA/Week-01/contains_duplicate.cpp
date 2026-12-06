// Problem: Contains Duplicate
// Link: https://leetcode.com/problems/contains-duplicate
// Pattern: hash set
// Time: O(n)   Space: O(n)

class Solution {
public:
    bool containsDuplicate(vector<int>& nums) {
        unordered_set<int> s;
        for(int num : nums){
            if(s.find(num)!=s.end()){
                return true;
            }
            s.insert(num);
        }
        return false;
    }
};