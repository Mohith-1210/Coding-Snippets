// Problem: Search Insertion Position
// Link: https://leetcode.com/problems/search-insert-position/
// Pattern: Binary Search
// Time: O(logn)   Space: O(1)

class Solution {
public:
    int searchInsert(vector<int>& nums, int target) {
        int st=0, end=nums.size()-1;
        while(st<=end){
            int mid=st+(end-st)/2;
            if(nums[mid]==target) return mid;
            else if(nums[mid]>target) end=mid-1;
            else st=mid+1;
        }
        return st;
    }
};