# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution: 

    def mergeLists(self, list1: ListNode, list2: ListNode):
        dummy = ListNode(-1)
        tail = dummy

        while list1 and list2:
            if list1.val >= list2.val:
                tail.next = list2
                list2 = list2.next
            else:
                tail.next = list1
                list1 = list1.next
            tail = tail.next
        
        tail.next = list1 if list1 else list2
        return dummy.next



    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        if not lists or len(lists)==0:
            return None

        while len(lists) > 1:
            mergedLists = []
            for i in range(0,len(lists),2):
                ll1 = lists[i]
                ll2 = lists[i+1] if i+1 < len(lists) else None
                mergedLists.append(self.mergeLists(ll1,ll2))
            
            lists = mergedLists

        return lists[0]

        
