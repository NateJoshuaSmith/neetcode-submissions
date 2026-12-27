# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        # head starts at the begining of the list
        #.        P     C.     N
        # null <- 1     2   -> 3 -> null
        #
        
        prev = None
        current = head

        while current:

            next_node = current.next

            current.next = prev

            prev = current

            current = next_node
        
        return prev

            
        