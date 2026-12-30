class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        res = 0
        n = len(nums)

        for bit in range(32):
            mask = 1 << bit
            x = y = 0
            for num in nums:
                if mask & num:
                    x += 1
            
            for i in range(1, n):
                if mask & i:
                    y += 1
            
            if x > y:
                res |= mask

        return res 