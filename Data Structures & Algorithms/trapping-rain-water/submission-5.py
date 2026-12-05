class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        leftMax = height[0]
        rightMax = height[right]
        water = 0

        while left < right:
            if leftMax < rightMax:
                left += 1
                leftMax = max(height[left], leftMax)
                water += leftMax - height[left]
            else:
                right -= 1
                rightMax = max(height[right], rightMax)
                water += rightMax - height[right]
        return water