// Problem: Daily Temperatures
// Link: https://leetcode.com/problems/daily-temperatures/
// Pattern: Monotonic Stack
// Time: O(n)   Space: O(n)

class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temperatures) {
        stack<int> st;
        vector<int> ans(temperatures.size(), 0);
        for(int i=0; i<temperatures.size(); i++){
            while(!st.empty() && temperatures[i] > temperatures[st.top()]){
                int prev = st.top();
                ans[prev] = i-prev;
                st.pop();
            }
            st.push(i);
        }
        return ans;
    }
};