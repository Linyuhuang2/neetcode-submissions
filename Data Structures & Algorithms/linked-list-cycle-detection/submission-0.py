# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """ 设立快慢指针
        只要有环，快慢指针才会二次相遇
        """

        # 初始化指针
        s = head
        f = head

        # 开始沿着链表while loop
        while f is not None and f.next is not None:
            s = s.next
            f = f.next.next
            if s is f:
                return True
        
        return False 