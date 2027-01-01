// Problem: First Bad Version
// Link: https://leetcode.com/problems/first-bad-version/
// Pattern: Binary Search (Lower Bound)
// Time: O(log n)   Space: O(1)

// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

class Solution {
public:
    int firstBadVersion(int n) {
       int left = 1;
       int right = n;

       while(left <= right){
        int mid = left+(right-left)/2;
        if(isBadVersion(mid)) right = mid;
        else left = mid+1;

        if(left == right) return left;
       } 
       return 0;
    }
};