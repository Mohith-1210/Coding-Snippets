// Problem: Longest Substring Without Repeating Characters
// Link: https://leetcode.com/problems/longest-substring-without-repeating-characters
// Pattern: Sliding Window
// Time: O(n)   Space: O(1)


class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        vector<int> last_seen(128, -1);
        int longest = 0;
        int left=0;
        for(int right=0; right<s.size(); right++){
            left=max(left, last_seen[s[right]]+1);
            longest = max(longest, right-left+1);
            last_seen[s[right]]=right;
        }
        return longest;

    }
};