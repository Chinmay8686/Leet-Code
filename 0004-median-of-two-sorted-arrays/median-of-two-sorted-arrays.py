class Solution:
    def findMedianSortedArrays(self, nums1, nums2):

        # Always perform binary search on smaller array
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m = len(nums1)
        n = len(nums2)

        low = 0
        high = m

        while low <= high:

            # Divide both arrays into two parts
            cut1 = (low + high) // 2
            cut2 = (m + n + 1) // 2 - cut1

            # Left and right elements
            left1 = float('-inf') if cut1 == 0 else nums1[cut1 - 1]
            right1 = float('inf') if cut1 == m else nums1[cut1]

            left2 = float('-inf') if cut2 == 0 else nums2[cut2 - 1]
            right2 = float('inf') if cut2 == n else nums2[cut2]

            # Check correct partition
            if left1 <= right2 and left2 <= right1:

                # Odd number of elements
                if (m + n) % 2 == 1:
                    return max(left1, left2)

                # Even number of elements
                else:
                    return (max(left1, left2) +
                            min(right1, right2)) / 2

            elif left1 > right2:
                high = cut1 - 1

            else:
                low = cut1 + 1