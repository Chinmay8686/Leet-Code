class Solution:
    def findMedianSortedArrays(self, nums1, nums2):

        # Combine both arrays
        arr = nums1 + nums2

        # Sort the combined array
        arr.sort()

        # Find total number of elements
        n = len(arr)

        # If number of elements is odd
        if n % 2 != 0:
            return float(arr[n // 2])

        # If number of elements is even
        else:
            mid1 = arr[n // 2 - 1]
            mid2 = arr[n // 2]

            return (mid1 + mid2) / 2