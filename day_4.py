import math
import random

tokens = ["pizza", "rice", "apples", "cake"]

probabilities = [0.60, 0.25, 0.10, 0.05]


def generate_token(temperature):

    if temperature == 0:
        index = probabilities.index(max(probabilities))
        return tokens[index]

    weights = []

    for probability in probabilities:
        weight = probability ** (1 / temperature)
        weights.append(weight)

    total = sum(weights)

    adjusted_probs = [
        weight / total for weight in weights
    ]

    selected = random.choices(
        tokens,
        weights=adjusted_probs,
        k=1
    )

    return selected[0]


for temperature in [0, 0.2, 1, 2]:

    print("Temperature:", temperature)

    for i in range(10):
        print(generate_token(temperature))

    print("----------------")