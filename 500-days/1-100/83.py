import heapq


def k_closest(points, k):
    distance = lambda x: x[0] ** 2 + x[1] ** 2
    return heapq.nsmallest(k, points, key=distance)


print(k_closest([[3, 3], [5, -1], [-2, 4]], 2))
