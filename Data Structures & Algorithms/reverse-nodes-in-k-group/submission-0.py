# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(-1,head)
        prevGroupTail = dummy

        while True:
            kth = self.getKth(prevGroupTail,k)
            if not kth:
                break
            nextGroupHead = kth.next

            prev, curr = nextGroupHead,prevGroupTail.next

            while curr!=nextGroupHead :
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
            
            tmp = prevGroupTail.next
            prevGroupTail.next = kth
            prevGroupTail = tmp
        
        return dummy.next



        

    def getKth(self,curr,k):
        while curr and k>0:
            k-=1
            curr = curr.next
        return curr
