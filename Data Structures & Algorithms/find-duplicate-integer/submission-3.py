# Fast And Slow Pointers: Time: O(n), Space: O(1)

'''
Floyd's Cycle Detection (Fast & Slow Pointers)
將陣列視為隱式鏈結串列：index -> nums[index]
重複數字會成為多個索引指向的目標，進而形成環的入口 (cycle entry)

'''
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Phase 1: 確認環存在並找到環內相遇點（注意：此處不一定是重複數字本身）
        slow, fast = 0, 0
        while True:
            slow = nums[slow]       # 沿值跳轉 1 步
            fast = nums[nums[fast]] # 沿值連續跳轉 2 步（非 index + 2）
            if slow == fast:
                break

        # Phase 2: 起點到環入口距離 == 相遇點沿環走到入口距離
        # 雙指標等速（每次 1 步）推進，首次相遇即為環入口（重複數值）
        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow
        