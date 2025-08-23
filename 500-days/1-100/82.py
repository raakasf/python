import heapq


def find_kth_largest(nums, k):
    heapq.heapify(nums)
    print("Heapified array:", nums)
    return heapq.nlargest(k, nums)[0]


print(find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))
