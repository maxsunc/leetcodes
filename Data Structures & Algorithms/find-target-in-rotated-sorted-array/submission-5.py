class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # phase 1 find the min value ( this is the amount we rotated the array)

        minIndex = 0

        l,r = 0, len(nums) - 1

        while r >= l:
            mid = l + (r - l) // 2
            
            if nums[mid] < nums[minIndex]:
                minIndex = mid
                r = mid - 1
            else:
                l = mid + 1
        offset = minIndex

        l, r = 0, len(nums) - 1

        while r >= l:
            mid = (l + (r-l) // 2)
            offsetedMid = (mid + offset) % len(nums)
            # print(f"searching {nums[offsetedMid]}")
            if nums[offsetedMid] == target:
                return offsetedMid
            elif nums[offsetedMid] > target:
                r = mid - 1
            else:
                l = mid + 1
        return -1 

        return 0
        # phase 2:
