from typing import Optional


class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head

        # Compute total length of the linked list
        length = 0
        node = head
        while node:
            length += 1
            node = node.next

        dummy = ListNode(0, head)
        step = 1

        while step < length:
            prev = dummy
            curr = dummy.next

            while curr:
                left = curr
                right = self._split(left, step)
                curr = self._split(right, step)

                merged_head, merged_tail = self._merge(left, right)
                prev.next = merged_head
                prev = merged_tail

            step <<= 1

        return dummy.next

    def _split(self, head: Optional[ListNode], step: int) -> Optional[ListNode]:
        """Detaches the first `step` nodes and returns the head of the remaining list."""
        for _ in range(step - 1):
            if not head:
                break
            head = head.next

        if not head:
            return None

        rest = head.next
        head.next = None
        return rest

    def _merge(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> tuple[Optional[ListNode], Optional[ListNode]]:
        """Merges two sorted lists and returns (head, tail) of the merged list."""
        dummy = ListNode(0)
        tail = dummy

        while l1 and l2:
            if l1.val <= l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next

        tail.next = l1 if l1 else l2
        while tail.next:
            tail = tail.next

        return dummy.next, tail