// Problem: Valid Parantheses
// Link: https://leetcode.com/problems/valid-parentheses/description/
// Pattern: Stack
// Time: O(n)   Space: O(n)

class Solution {
public:
    bool isValid(string s) {
        stack<int> st;
        for (char curr : s){
            if(!st.empty()){
                if((st.top()=='{' && curr=='}') || (st.top()=='(' && curr==')') || (st.top()=='[' && curr==']')){
                    st.pop();
                    continue;
                }
            }
            st.push(curr);
        }
        return st.empty();
    }
};