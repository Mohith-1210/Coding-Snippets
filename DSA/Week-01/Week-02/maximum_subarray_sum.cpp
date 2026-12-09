// Problem: Maximum Subarray Sum
// Link: https://leetcode.com/problems/maximum-subarray/
// Pattern: Kadane's Algorithm
// Time: O(n)   Space: O(1)

class Solution {
public:
    int maxSubArray(vector<int>& nums) {
        int max_sum=nums[0], curr_sum=nums[0];
        for(int i=1; i<nums.size(); i++){
            curr_sum=max(curr_sum+nums[i], nums[i]);
            max_sum=max(max_sum, curr_sum);
        }
        return max_sum;
    }
};