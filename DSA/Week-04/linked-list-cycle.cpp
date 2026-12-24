// Problem: Linked List Cycle
// Link: https://leetcode.com/problems/linked-list-cycle/
// Pattern: Linked List (Floyd's Cycle Detection / Fast & Slow Pointers)
// Time: O(n)   Space: O(1)

/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode(int x) : val(x), next(NULL) {}
 * };
 */
class Solution {
public:
    bool hasCycle(ListNode *head) {
        ListNode *fast=head;
        ListNode *slow=head;
        
        while(fast!=nullptr && fast->next!=nullptr){
            fast=fast->next->next;
            slow=slow->next;
            if(fast == slow) return true;
        }
        return false;
    }
};