# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        count = 0
        counter = 0
        curr = head
        while curr:
            count += 1
            curr = curr.next
        count //= 2
        curr = head
        while counter < count:
            curr = curr.next
            counter += 1
        return curr