// Problem: Find First and Last Position of Element in Sorted Array
// Link: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/
// Pattern: Binary Search
// Time: O(logn)   Space: O(1)

class Solution {
public:
    vector<int> searchRange(vector<int>& nums, int target) {
        int first = positions(nums, target, true);
        if(first==-1) return{-1,-1};
        int second = positions(nums, target, false);
        return {first, second};
    }

    int positions(vector<int>& nums, int target, bool isFirst){
        int st=0, end=nums.size()-1;
        int ans=-1;
        while(st<=end){
            int mid=st+(end-st)/2;
            if(nums[mid]==target){
                ans=mid;
                if(isFirst) end=mid-1;
                else st=mid+1;
            }
            else if(nums[mid]>target) end=mid-1;
            else st=mid+1;
        }
        return ans;
    }
};