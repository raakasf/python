import re

m = re.search(r"<.*>", "<a><b>")
print(m.group())
