"""Train a single perceptron to model the AND logic gate."""

TRAINING_DATA = [
    ([0, 0], 0),
    ([0, 1], 0),
    ([1, 0], 0),
    ([1, 1], 1),
]


def step(value: float) -> int:
    return 1 if value >= 0 else 0


class Perceptron:
    def __init__(self, learning_rate: float = 0.1) -> None:
        self.weights = [0.0, 0.0]
        self.bias = 0.0
        self.learning_rate = learning_rate

    def predict(self, inputs: list[int]) -> int:
        total = sum(w * x for w, x in zip(self.weights, inputs)) + self.bias
        return step(total)

    def train(self, data: list[tuple[list[int], int]], epochs: int = 20) -> None:
        for _ in range(epochs):
            for inputs, target in data:
                prediction = self.predict(inputs)
                error = target - prediction
                for index, value in enumerate(inputs):
                    self.weights[index] += self.learning_rate * error * value
                self.bias += self.learning_rate * error


def main() -> None:
    model = Perceptron()
    model.train(TRAINING_DATA)

    print("AND gate predictions")
    for inputs, expected in TRAINING_DATA:
        print(f"{inputs} -> {model.predict(inputs)} (expected {expected})")


if __name__ == "__main__":
    main()
