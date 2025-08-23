from transformers import pipeline

classifier = pipeline("sentiment-analysis")
result = classifier("I love AI and Python!")
print(result[0]["label"])
