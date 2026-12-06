// Problem: Longest Consecutive Sequence
// Link: https://leetcode.com/problems/longest-consecutive-sequence
// Pattern: hash set
// Time: O(n)   Space: O(n)

class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        int n = nums.size();
        if(n==0 || n==1) return n;
        unordered_set<int> s(nums.begin(), nums.end());
        int curr, count, longest=1;

        for(int num : s){
            count=1;
            if(s.find(num-1) == s.end()){
                curr=num;
                count=1;
                while(s.find(curr+1)!=s.end()){
                    count++;
                    curr++;
                }
            }
            longest = max(count, longest);
        }
        return longest;
    }
};