import json

from graph.nodes.intent_classifier import (
    classify_intent
)

with open(
    "evals/intent_dataset.json",
    "r",
    encoding="utf-8"
) as f:

    dataset = json.load(f)

correct = 0

total = len(dataset)

print("\nRunning Evaluation\n")

for example in dataset:

    query = example["query"]

    expected = example["expected_intent"]

    predicted = classify_intent(query)

    success = predicted == expected

    if success:
        correct += 1

    status = (
        "PASS"
        if success
        else "FAIL"
    )

    print(
        f"{status} | "
        f"Expected={expected} | "
        f"Predicted={predicted} | "
        f"{query}"
    )

accuracy = (
    correct / total
) * 100

print("\n")
print("=" * 50)

print(
    f"Accuracy: "
    f"{accuracy:.2f}%"
)

print(
    f"Correct: "
    f"{correct}/{total}"
)

print("=" * 50)