class Solution:
    def search(self, nums: List[int], target: int) -> int:   
        l = 0
        r = len(nums)-1
        while l<r:
            m = l + (r-l) // 2
            if nums[m] <= nums[r]:
                r = m
            else:
                l = m + 1
        pivot = l
        left = 0
        right = len(nums)-1
        if nums[pivot] <= target <= nums[right]:
            left = pivot
        else:
            right = pivot - 1
        
        while left <= right:
            m = left + (right-left) // 2
            if nums[m] == target:
                return m
            elif nums[m] < target:
                left = m+1
            else:
                right = m-1
        return -1