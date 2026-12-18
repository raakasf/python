import json
data = '{"a": 1, "b": 2}'
result = json.loads(data)
print(result["a"])
