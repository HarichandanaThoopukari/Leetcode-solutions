# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeKLists(self, lists):
        """
        :type lists: List[Optional[ListNode]]
        :rtype: Optional[ListNode]
        """
        res=[]
        for i in lists:
            temp=i
            while temp:
                res.append(temp.val)
                temp=temp.next
        res.sort()
        head=ListNode()
        temp=head
        for i in range(len(res)):
            temp.next=ListNode(res[i])
            temp=temp.next
        return head.next
       

        
        