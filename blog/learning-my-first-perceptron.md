# Learning My First Perceptron: Teaching Python the AND Gate

*Learning note · Machine Learning · Python*

One of the simplest ways to understand machine learning is to build a tiny model yourself. A perceptron is a basic artificial neuron that combines inputs with weights, adds a bias, and applies an activation function.

## The problem

The AND gate returns 1 only when both inputs are 1:

| Input A | Input B | Output |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

## How the model learns

The perceptron calculates a weighted sum, makes a prediction, compares it with the expected answer, and adjusts its weights and bias when it makes a mistake. Repeating this process over the examples allows it to learn the AND pattern.

I implemented this exercise in pure Python, without a machine-learning library, so the underlying steps are visible.

**Code:** [Perceptron AND Gate project](../projects/perceptron-and-gate/)

## What I learned

- Weights control how strongly each input contributes.
- The bias shifts the activation threshold.
- Training updates parameters based on prediction error.
- A single perceptron can learn linearly separable patterns, but not XOR.

## Next experiment

My next step is to compare this simple model with a small neural network and explore how hidden layers help learn patterns a single perceptron cannot represent.

*This is a learning journal entry: the goal is to document experiments, explain what worked, and keep improving through practice.*
