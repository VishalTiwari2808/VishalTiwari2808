# Perceptron: Learning the AND Gate

A tiny machine-learning exercise that implements a single-layer perceptron using only the Python standard library. It learns the AND logic gate from four labelled examples.

## Concepts
- Inputs, weights, and bias
- Weighted sums and a step activation function
- Prediction errors and weight updates
- Training over multiple epochs

## Run
```bash
python perceptron.py
```

The script prints the learned predictions for all four input combinations.

## Limitations
A single perceptron can learn linearly separable patterns such as AND and OR, but it cannot learn XOR. This is an educational demonstration, not a general-purpose model.
