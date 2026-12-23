


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:     
    def modifiedList(self, nums, head):
        dummy = ListNode(0)
        
        dummy.next = head
        current = dummy.next
        
        while current:
            next_node = current.next
            if current.val in nums:
                current = next_node
            else:
                current = current.next
        
        return dummy.next
s=Solution()
print(s.modifiedList())
