# Grover's Search Algorithm

A pure implementation of **Grover's Algorithm** using **IBM Qiskit**. This project demonstrates the "Quadratic Speedup" capability of quantum computing, allowing the identification of a specific state within an unsorted database with significantly fewer steps than a classical computer.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Qiskit](https://img.shields.io/badge/Qiskit-1.0%2B-6a0dad)
![Algorithm](https://img.shields.io/badge/Algorithm-Search-orange)

## Overview

Imagine looking for a specific item in an unsorted list of $N$ items.
* **Classical Computer:** In the worst case, it must check items one by one. Complexity: $O(N)$.
* **Quantum Computer (Grover):** It manipulates probability amplitudes to find the item in $\approx \sqrt{N}$ steps. Complexity: $O(\sqrt{N})$.

In this implementation ($N=4$ states), a classical computer needs on average 2.25 guesses. **Grover's algorithm finds the answer in exactly 1 attempt.**

## Theoretical Background

The algorithm relies on **Amplitude Amplification**. It doesn't "search" in the traditional sense; it increases the probability of measuring the correct state while suppressing the wrong ones.

It consists of two main blocks repeated iteratively:

### 1. The Oracle (The "Black Box")
The Oracle "marks" the valid solution by inverting its phase (flipping the sign of its amplitude).
In our case (Target = $|11\rangle$), the Oracle acts as follows:
* $|00\rangle \to |00\rangle$
* $|11\rangle \to -|11\rangle$ (Phase Flip)

### 2. The Diffuser (The "Inversion about the Mean")
This operator amplifies the difference created by the Oracle. It performs a reflection around the average amplitude. Since the target state was negative (far from the average), it is reflected to a very high positive value (probability $\approx 1$).

## The Circuit (2 Qubits)

We implement the search for the state **$|11\rangle$**.

![Grover Circuit](images/grover_circuit_11.png)

1.  **Initialization:** `H-gates` create a uniform superposition. All states ($00, 01, 10, 11$) exist with 25% probability.
2.  **Oracle:** A `Controlled-Z` (CZ) gate flips the phase of $|11\rangle$.
3.  **Diffuser:** A sequence of `H`, `X`, and `CZ` gates performs the amplitude amplification.
4.  **Measurement:** The system collapses to the target state.

## Results & Verification

We ran the algorithm on the `AerSimulator` (1000 shots).

```text
Target State: |11>
Total Shots: 1000
Success Count: 1000
Success Rate: 100%
```

**Histogram Analysis:**

As shown below, the probability of measuring |11> reaches **100%** (deterministic result) after a single iteration, proving the efficiency of the algorithm for N = 4.

![Result Histogram](images/grover_histogram_11.png)

## Installation & Usage

**Prerequisites:**
- Python 3.10+
- Qiskit 1.0+

**Setup:**
```bash
# Clone the repository
git clone https://github.com/numaguiot/grover-algorithm.git
cd grover-algorithm

# Create virtual env
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install qiskit qiskit-aer matplotlib
```
**Run the Algorithm:**
```bash
python grover_search.py
```

## Author
**Numa Guiot**
- LinkedIn: [numaguiot](https://www.linkedin.com/in/numaguiot/)
- Built with IBM Qiskit

## License
Academic Project - Open Source (MIT License)

