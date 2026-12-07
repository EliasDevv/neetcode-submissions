# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        current = head

        while current:
            length +=1
            current = current.next
        position = length - n
        dummy = ListNode(0, head)
        prev = dummy
        current = head

        while position > 0:
            position -=1
            prev = current
            current = current.next

        prev.next = current.next
        return dummy.next

