# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        arr = []
        arr.append(0)
        curr = head
        while curr != None:
            arr.append(curr)
            curr = curr.next
        l = left
        r = right
        while l < r:
            temp = arr[l]
            arr[l] = arr[r]
            arr[r] = temp
            l += 1
            r -= 1
        if len(arr) == 1:
            return None
        if len(arr) == 2:
            return head
        else:
            head = None
            curr = None
            for i in range(1, len(arr) - 1):
                if not head:
                    head = arr[i]
                    curr = head
                curr.next = arr[i + 1] 
                curr = curr.next
            curr.next = None
        return head     
        
