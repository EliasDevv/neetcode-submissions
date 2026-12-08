# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        current = head
        dummy = ListNode(0, head)
        prev = dummy
        length = 0
        while current:
            length +=1
            current = current.next
        current = head
        position = length - n

        for i in range(position):
            prev = prev.next
            current = current.next
        prev.next = current.next
        return dummy.next