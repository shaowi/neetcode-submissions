class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l = 0
        r = n - 1 

        def binarySearch(l: int, r: int):
            while l <= r:
                m = l + (r - l) // 2
                if target == nums[m]:
                    return m
                if target > nums[m]:
                    l = m + 1
                else:
                    r = m - 1
            return -1
            
        while l < r:
            m = l + (r - l) // 2
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
        
        smallest_el_idx = l

        leftSearchIdx = binarySearch(0, smallest_el_idx - 1)
        if leftSearchIdx > -1:
            return leftSearchIdx
        
        return binarySearch(smallest_el_idx, n - 1)

