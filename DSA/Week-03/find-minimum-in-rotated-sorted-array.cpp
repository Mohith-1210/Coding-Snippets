// Problem: Find Minimum In Rotated Sorted Array
// Link: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/
// Pattern: Binary Search
// Time: O(logn)   Space: O(1)

class Solution {
public:
    int findMin(vector<int>& nums) {
        int st=0, end=nums.size()-1;
        while(st<end){
            int mid=st+(end-st)/2;
            if(nums[mid]>=nums[end]) st=mid+1;
            else end=mid;
        }
        return nums[st];
    }
};