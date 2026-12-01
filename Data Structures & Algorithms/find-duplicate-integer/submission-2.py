# Negative Marking, Time: O(n), Space: O(1)
'''
「翻轉正負號」代表「已看過」：當我們第一次看到數字 x 時，就去把對應位置 nums[x - 1] 乘上 -1 變成負數，代表「x 已經來簽到過了」。

遇到負數代表「重複了」：因為原本陣列裡的數字都是正數，如果某次算出的目標位置 nums[idx] 已經是負數，就表示之前已經有相同的數字來把這裡翻成負數了——這就代表目前的 abs(num) 就是重複的數字。
'''
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        for num in nums:
            idx = abs(num) - 1
            if nums[idx] < 0:  # 代表有相同的數字來把這裡翻成負數了
                return abs(num)
            else:
                nums[idx] *= -1
            
        return -1