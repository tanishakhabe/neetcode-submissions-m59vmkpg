# Definition for singly-linked list.

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:

        # find the middle of the list 
        slow = head
        fast = head
        while fast and fast.next: 
            fast = fast.next.next
            slow = slow.next


        # reverse the second half of the list
        prev, curr = None, slow
        while curr: 
            tmp = curr.next 
            curr.next = prev
            prev = curr 
            curr = tmp


        # compare first and second half 
        l, r = head, prev 
        while r: 
            if l.val != r.val: 
                return False
            else: 
                l = l.next 
                r = r.next
        return True




        
        