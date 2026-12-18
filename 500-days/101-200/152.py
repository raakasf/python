import re
text = "ab12cd34ef56"
matches = re.findall(r"(\d{2})([a-z]{2})", text)
print(matches)
