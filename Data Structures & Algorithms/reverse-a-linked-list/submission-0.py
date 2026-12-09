# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """ 原地反转原链表
        用前后两个指针，暂存下一个节点，反转当前节点的箭头，推动前后指针
        """
        # 初始化指针和变量
        prev = None # 之前 指针，初始化为None
        curr = head # 当前 指针，初始化为head

        # 开始在链表内循环，当前 指针作为循环主体：
        while curr is not None: 
            nxt = curr.next # 1. 暂存下一个节点
            curr.next = prev # 2. 反转指针方向，给curr的next赋值为他之前的元素
            prev = curr # 3. 之前 指针向后走 （之前变成了当前）
            curr = nxt # 4. 当前 指针向后走 （当前变成了暂存的下一个）
        
        return prev



