# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # 新建占位符，给当前节点赋值
        dummy = ListNode(0)
        curr = dummy

        # 新建while循环比较每个node val大小
        while list1 is not None and list2 is not None:
            # 若list1的node值较大（或相等），list1的node值就作为curr的下一个；同时list1推进下一个node；
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            # 反之，list2node值作为curr的下一个，list2推进下一个note
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next # curr往前走一步，走到新node后面；

        # 循环结束时，寻找还没结束的链表，还生下的元素就作为curr.next收尾。
        if list1 is not None:
            curr.next = list1
        else:
            curr.next = list2
        # dummy是新链表开头的占位符，真正的新链表开头是dummy.next
        return dummy.next
