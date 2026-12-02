# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow,fast=head,head.next
       
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        
        cur=slow
        prev=None
        while cur:
            temp=cur.next
            cur.next=prev
            prev=cur
            cur=temp
        cur2=head
        while cur2 and prev:
            next_cur=cur2.next
            next_prev=prev.next
            cur2.next=prev
            prev.next=next_cur
            cur2=next_cur
            prev=next_prev
        
        
        

        