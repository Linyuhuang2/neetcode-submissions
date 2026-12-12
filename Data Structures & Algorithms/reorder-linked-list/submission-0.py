# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """三个while loop：
        找中点+拆开；反转后半段；交替合并；
        """

        if not head or not head.next:
            return

        # 初始化快慢指针
        s = head
        f = head

        # 找中点 拆开原链表
        while f is not None and f.next is not None:
            s = s.next
            f = f.next.next

        # whileloop结束以后，
        second = s.next #第二段的起点node
        s.next = None # 第一段结尾赋值None

        #反转后半段
        prev = None
        curr = second
        while curr:
            nxt = curr.next # 让second.next（也就是第二段[1]）指向nxt 
            curr.next = prev # [0]的下一个指向prev，也就是None
            prev = curr # prev 赋值为curr 
            curr = nxt # curr赋值为nxt 也就是curr.next
        
        # 交叉合并新链表
        first = head
        second = prev

        while second:
            tmp1 = first.next
            tmp2 = second.next

            first.next = second
            second.next = tmp1

            first = tmp1
            second = tmp2
