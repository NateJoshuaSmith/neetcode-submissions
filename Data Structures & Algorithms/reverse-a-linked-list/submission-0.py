# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        prev = None
        current = head

        # next node = the next node from head 1->2 its on 2
        # now we reverse the list and have the next arrow point to prev
        # then we want to move prev to current
        # now we want to advance current to the next node since we have 
        # changed the direction of the pointer
        while current:

            next_node = current.next

            current.next = prev

            prev = current

            current = next_node
        
        return prev




        