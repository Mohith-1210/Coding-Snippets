// Problem: Binary Tree Level Order Traversal
// Link: https://leetcode.com/problems/binary-tree-level-order-traversal/
// Pattern: Tree (BFS / Level-Order Queue)
// Time: O(n)   Space: O(w)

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
public:
    vector<vector<int>> levelOrder(TreeNode* root) {
        vector<vector<int>> ans;
        if(!root) return ans;

        queue<TreeNode*> queue;
        queue.push(root);

        while(!queue.empty()){
            vector<int> level;
            int LevelSize = queue.size();
            for(int i=0; i<LevelSize; i++){
                TreeNode* node = queue.front();
                queue.pop();

                level.push_back(node->val);

                if(node->left) queue.push(node->left);
                if(node->right) queue.push(node->right);
            }
            ans.push_back(level);
        }
        return ans;
    }
};