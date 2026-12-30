// Problem: Diameter of Binary Tree
// Link: https://leetcode.com/problems/diameter-of-binary-tree/
// Pattern: Tree (DFS / Postorder Height)
// Time: O(n)   Space: O(h)

/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
        int diameter = 0;
public:
    int diameterOfBinaryTree(TreeNode* root) {
        dfs(root);
        return diameter;
    }

private:
    int dfs(TreeNode* root){
        if(!root) return 0;

        int l = dfs(root->left);
        int r = dfs(root->right);

        diameter = max(l+r, diameter);

        return 1 + max(l,r);
    }
};