// Problem: Koko Eating Bananas
// Link: https://leetcode.com/problems/koko-eating-bananas/
// Pattern: Binary Search
// Time: O(nlogM)   Space: O(1)
// Finding max element->O(n) Binary Search->O(logM)


class Solution {
public:
    int minEatingSpeed(vector<int>& piles, int h) {
        int left=1;
        int right = *max_element(piles.begin(), piles.end());
        while(left < right){
            int mid=left+(right-left)/2;
            long long hours = 0;
            
            for(int pile : piles){
                hours+=(pile+mid-1LL)/mid;
                if(hours>h) break;
            }

            if(hours<=h) right=mid;
            else left=mid+1;
        }
        return left;
    }
};