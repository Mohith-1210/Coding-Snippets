// Problem: Reverse Linked List
// Link: https://leetcode.com/problems/reverse-linked-list/
// Pattern: Linked List (In-place Pointer Reversal)
// Time: O(n)   Space: O(1)

class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        ListNode* node=nullptr;
        while(head!=nullptr){
            ListNode* temp=head->next;
            head->next=node;
            node=head;
            head=temp;
        }
        return node;
    }
};