class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        length = len(nums)
        steps = k % length if k > length else k
        print(steps)
        # cut off at lastIdx - steps
        right_side = nums[0:(length - steps)]
        left_side = nums[(length - steps):length]
        nums[0:steps] = left_side
        nums[steps:length] = right_side

        