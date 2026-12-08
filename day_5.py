allowed_categories = [
    "Positive",
    "Negative",
    "Neutral"
]

model_responses = [
    "Positive",
    "Negative",
    "The sentiment is Positive",
    "Happy",
    "Neutral"
]

correct = 0
incorrect = 0

for response in model_responses:

    response = response.strip()

    if response in allowed_categories:

        correct += 1
        print(response, "-> Valid")

    else:

        incorrect += 1
        print(response, "-> Invalid")

total = len(model_responses)

accuracy = (correct / total) * 100

print("Valid responses:", correct)
print("Invalid responses:", incorrect)
print("Format compliance:", accuracy, "%")