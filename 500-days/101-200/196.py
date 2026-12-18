import copy
lst1 = [1, 2, [3, 4]]
lst2 = copy.copy(lst1)
lst2[2][0] = 5
