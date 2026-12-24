class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # Set Initial rightMax to -1
        # Iterate the array in reverse order
        # rightMax = max(rightMax, arr[i])
        rightMax = -1
        for i in range(len(arr) - 1, -1, -1):
            newMax = max(rightMax, arr[i])
            arr[i] = rightMax
            rightMax = newMax
        return arr