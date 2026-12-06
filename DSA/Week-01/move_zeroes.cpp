    // Problem: Move Zeroes
    // Link: https://leetcode.com/problems/move-zeroes
    // Pattern: two pointers
    // Time: O(n)   Space: O(1)

class Solution {
public:
    void moveZeroes(vector<int>& nums) {
        int k=0;
        for(int i=0; i<nums.size(); i++){
            if(nums[i]!=0){
                swap(nums[i], nums[k]);
                k++;
            }
        }
    }
};