class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # 4 pointers: 
        # 1 main achor
        # 1 for looking ahead and detecting the 3+ dupe
        # 2 to switch the dupe to the end
        ptr1, ptr2, ptrd1, ptrd2, ctr, length = 0, 0, 0, 0, 1, len(nums)
        while ptr2 < length - 1:
            ptr2 += 1
            if nums[ptr1] == nums[ptr2]:
                ctr += 1
                if (ctr > 2):
                    print(nums[ptr2])
                    ptrd1, ptrd2 = ptr2, ptr2 + 1
                    while ptrd2 < length:
                        # Switcharoo
                        temp = nums[ptrd1]
                        nums[ptrd1] = nums[ptrd2]
                        nums[ptrd2] = temp
                        ptrd1 += 1
                        ptrd2 += 1
                    length -= 1
                    ptr2 -= 1
            else:
                # reset looker pointers
                ctr = 1
                ptr1 = ptr2 
        return length