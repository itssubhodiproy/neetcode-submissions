# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import sys
sys.setrecursionlimit(10000)

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        def reverse_LL(head, tail):
            prev = None
            new_tail = head

            while(head!=tail):
                next_node = head.next
                head.next = prev
                prev = head
                head = next_node

            return prev, new_tail

        def recursive(curr_ptr, head, counter):
            if curr_ptr is None:
                return head

            if counter == k:
                next_group = curr_ptr.next
                new_head, new_tail = reverse_LL(head, next_group)

                new_tail.next = recursive(next_group, next_group, 1)
                return new_head
            else:
                return recursive(curr_ptr.next, head, counter+1)

        return recursive(head, head, 1)
        