# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # maintain a carry flag
        # 
        head = new_list = ListNode(-1)
        carry = 0
        while l1 or l2 or carry:
            total = (l1.val if l1 else 0) + (l2.val if l2 else 0) + carry
            curr = total % 10
            carry = total >= 10
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
            
            new_list.next = ListNode(curr)
            new_list = new_list.next
        
        return head.next