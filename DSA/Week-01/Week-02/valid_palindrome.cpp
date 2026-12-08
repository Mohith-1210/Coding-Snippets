// Problem: Valid Palindrome
// Link: https://leetcode.com/problems/valid-palindrome
// Pattern: Two Pointers
// Time: O(n)   Space: O(1)

class Solution {
public:
    bool isPalindrome(string s) {
        int n=s.size();
        int l=0, r=n-1;
        while(l<r){
            if(!isalnum(s[l])){
                l++;
                continue;
            } 
            else if (!isalnum(s[r])){
                r--;
                continue;
            }
            else if(tolower(s[r]) != tolower(s[l])) return false;
            l++;
            r--;
        }
        return true;
    }
};