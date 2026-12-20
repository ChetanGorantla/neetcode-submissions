# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # reverse second half and merge
        slow = head
        jump = head
        while jump and jump.next:
            jump = jump.next.next
            slow = slow.next
        second = slow.next
        slow.next = None
        # reverse second to the end
        prev = None
        # 2 4
        # 8 6
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        
        # prev is the start of the second half reversed
        # iterate between head and prev
        while prev:
            #print(head.val)
            #print(prev.val)
            
            head_nxt = head.next
            second_nxt = prev.next
            head.next = prev
            prev.next = head_nxt
            head = head_nxt
            prev = second_nxt
        
