class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        seen = set()
        for i in range (len(nums)):
            if nums[i] not in seen:
                seen.add(nums[i])
        seen = sorted(list(seen))
        for i in range (len(seen)):
            nums[i] = seen[i]
        return len(seen)