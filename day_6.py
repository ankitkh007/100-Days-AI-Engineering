models = [
    {
        "name": "Model A",
        "accuracy": 96,
        "latency": 1.2,
        "cost": 0.0008
    },
    {
        "name": "Model B",
        "accuracy": 99,
        "latency": 4.5,
        "cost": 0.005
    },
    {
        "name": "Model C",
        "accuracy": 92,
        "latency": 0.8,
        "cost": 0.0004
    }
]

min_accuracy = 95
max_latency = 2
monthly_budget = 300

daily_requests = 10000

eligible_models = []

for model in models:

    monthly_cost = (
        model["cost"] * daily_requests * 30
    )

    if (
        model["accuracy"] >= min_accuracy
        and model["latency"] <= max_latency
        and monthly_cost <= monthly_budget
    ):

        eligible_models.append(model)


if eligible_models:

    best_model = min(
        eligible_models,
        key=lambda model: model["cost"]
    )

    print("Selected model:", best_model["name"])

else:

    print("No suitable model found.")