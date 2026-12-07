// Problem: Best Time to Buy and Sell Stock
// Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock
// Pattern: Single Pass
// Time: O(n)   Space: O(1)


class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int max_profit=0;
        int buy = prices[0];
        for(int i=1; i<prices.size(); i++){
            buy = min(prices[i], buy);
            max_profit = max(max_profit, prices[i]-buy);
        }
        return max_profit;
    }
};