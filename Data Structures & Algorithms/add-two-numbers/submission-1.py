# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        num = 0
        mul = 1
        while l1:
            num += l1.val * mul
            mul *= 10
            l1 = l1.next
        mul = 1
        while l2:
            num += l2.val * mul
            mul *= 10
            l2 = l2.next
        head = ListNode(0)
        ptr = head
        while num > 0:
            ptr.next = ListNode(num % 10)
            num //= 10
            ptr = ptr.next
        return head.next if head.next else head
            
