class Solution:
    def sortArray(self, nums: list[int]) -> list[int]:
        n = len(nums)
        for i in range(n // 2 - 1, -1, -1):
            self.heapifyDown(nums, i, n)
        for i in range(n - 1, 0, -1):
            nums[0], nums[i] = nums[i], nums[0]
            self.heapifyDown(nums, 0, i)
        return nums

    def heapifyDown(self, arr, ind, n):
        largest = ind
        left = 2 * ind + 1
        right = 2 * ind + 2

        if left < n and arr[left] > arr[largest]:
            largest = left

        if right < n and arr[right] > arr[largest]:
            largest = right

        if largest != ind:
            arr[ind], arr[largest] = arr[largest], arr[ind]
            self.heapifyDown(arr, largest, n)
        