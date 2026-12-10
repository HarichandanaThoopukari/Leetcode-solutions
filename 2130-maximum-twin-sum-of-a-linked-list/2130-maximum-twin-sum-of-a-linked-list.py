# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        if head is None:
            return None
      
        slow=head
        fast=head
        prev=None
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        temp=slow
    
        prev=None
        while temp:
            nextnode=temp.next
            temp.next=prev
            prev=temp
            temp=nextnode
        first=head
        second=prev
        m=0
        while first and second:
            ans=first.val+second.val
            if ans>m:
                m=ans
            first=first.next
            second=second.next
        return m

        