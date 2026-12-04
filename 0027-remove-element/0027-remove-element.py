class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        # find the index of element = val
        # save the index, move forward until the last index
        # switch last index value with the index of element = val
        newArr = []
        for i in range (len(nums)):
            if nums[i] != val:
                newArr.append(nums[i])
        for i in range (len(newArr)):
            nums[i] = newArr[i]
        return len(newArr)
