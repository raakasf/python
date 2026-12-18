from collections import Counter
data = "aabbccabc"
counter = Counter(data)
print(counter.most_common(2))
