# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #iterative solution
        previous_node = None
        current_node = head

        while current_node:#while the loop hasnt pushed the current node out of bounds 
            next_node = current_node.next # store next node in a temp variable
            current_node.next = previous_node# inverting the arrows on the listc
            previous_node = current_node# move old node pointer  forward
            current_node = next_node # move current node pointer forward
        return previous_node# because its the new head on the last iteration
        