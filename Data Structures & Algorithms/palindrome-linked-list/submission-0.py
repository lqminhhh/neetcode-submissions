# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        temp = head
        stack = []
        cnt = 0
        while temp:
            cnt += 1
            stack.append(temp.val)
            temp = temp.next

        mid = (cnt // 2) + 1

        temp = head
        while mid > 0 and temp:
            if temp.val == stack[-1]:
                stack.pop()
            else:
                return False
            temp = temp.next
        return True
