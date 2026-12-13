from typing import Optional


class Solution:
    def getIntersectionNode(
        self, headA: ListNode, headB: ListNode
    ) -> Optional[ListNode]:
        ptr_a, ptr_b = headA, headB

        while ptr_a is not ptr_b:
            ptr_a = ptr_a.next if ptr_a else headB
            ptr_b = ptr_b.next if ptr_b else headA

        return ptr_a