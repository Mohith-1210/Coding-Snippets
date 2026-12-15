// Problem: Container with most water
// Link: https://leetcode.com/problems/container-with-most-water/description/
// Pattern: Two-pointer
// Time: O(n)   Space: O(1)


class Solution {
public:
    int maxArea(vector<int>& height) {
        int max_water=0;
        int left=0, right=height.size()-1;
        while(left<right){
            int curr_water = min(height[left], height[right])*(right-left);
            if(height[right]<height[left]) right--;
            else left++;
            max_water = max(curr_water, max_water);
        }
        return max_water;
    }
};