# Foundations of Quantum Computing: Theory and Implementation

A book that builds quantum computing up from first principles, from qubits and gates through
Deutsch–Jozsa, Simon, the Quantum Fourier Transform, phase estimation, Shor's algorithm and
Grover's search / amplitude amplification. Every chapter favours intuition and complete
derivations over compressed formalism, and is paired with runnable Qiskit code.

It grew out of my own attempt to learn the subject from *Nielsen & Chuang* and from various other books,
lecture notes and YouTube lectures. Some of the most relevant ones:

- Michael Nielsen and Isaac Chuang, *Quantum Computation and Quantum Information*
- Eleanor Rieffel and Wolfgang Polak, *Quantum Computing: A Gentle Introduction*
- Scott Aaronson, [*Introduction to Quantum Information Science*](https://www.scottaaronson.com/qclec.pdf)
- Ronald de Wolf, [*Quantum Computing: Lecture Notes*](https://arxiv.org/abs/1907.09415)
- Andrew Childs, [*Lecture Notes on Quantum Algorithms*](https://www.cs.umd.edu/~amchilds/qa/)
- Lin Lin, [*Lecture Notes on Quantum Algorithms for Scientific Computation*](https://arxiv.org/abs/2201.08309)
- John Watrous, [*Quantum Computation*](https://cs.uwaterloo.ca/~watrous/QC-notes/) lecture notes
- Lecture notes by Richard Cleve, Richard Jozsa, Ashley Montanaro, John Preskill and Umesh Vazirani
- The [Qiskit Textbook](https://github.com/Qiskit/textbook)

## Read the book

**[Download the latest PDF](https://github.com/Nihar-Shah2001/Quantum_Computing_Notes/releases/latest)** (from GitHub Releases).

The book is a working draft. Corrections and suggestions are very welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

## Chapters and companion notebooks

| # | Chapter | Notebook |
|---|---------|----------|
| 1 | Introduction | |
| 2 | Axioms of Quantum Mechanics | |
| 3 | Qubits and Quantum Gates | [ch03_qubits_and_quantum_gates](notebooks/ch03_qubits_and_quantum_gates.ipynb) |
| 4 | Quantum Circuits | |
| 5 | Entanglement | [ch05_entanglement](notebooks/ch05_entanglement.ipynb) |
| 6 | Elitzur–Vaidman Bomb Detection | |
| 7–8 | Deutsch's Algorithm, Deutsch–Jozsa Algorithm | [ch07-08_deutsch_and_deutsch_jozsa](notebooks/ch07-08_deutsch_and_deutsch_jozsa.ipynb) |
| 9 | Bernstein–Vazirani Algorithm | [ch09_bernstein_vazirani](notebooks/ch09_bernstein_vazirani.ipynb) |
| 10 | Simon's Algorithm | [ch10_simon](notebooks/ch10_simon.ipynb) |
| 11 | Discrete Log Problem | |
| 12 | Quantum Fourier Transform | [ch12_quantum_fourier_transform](notebooks/ch12_quantum_fourier_transform.ipynb) |
| 13 | Phase Estimation | [ch13_phase_estimation](notebooks/ch13_phase_estimation.ipynb) |
| 14 | Order Finding | [ch14_order_finding](notebooks/ch14_order_finding.ipynb) |
| 15 | Shor's Algorithm | [ch15_shor](notebooks/ch15_shor.ipynb) |
| 16 | Grover's Search Algorithm | [ch16_grover](notebooks/ch16_grover.ipynb) |
| A | Linear Algebra and Calculus Prerequisites | |
| B | Classical Computations | |
| C | Qiskit | [appC_qiskit_introduction](notebooks/appC_qiskit_introduction.ipynb) |

### Running the notebooks

The notebooks target **Qiskit 1.x**. Qiskit 2.0 removed some APIs they use.

```sh
python -m venv .venv && source .venv/bin/activate
pip install -r notebooks/requirements.txt
jupyter lab notebooks/
```

`ch15_shor.ipynb` imports helper functions from `ch14_order_finding.ipynb`, so run it from inside `notebooks/`.

To check that every notebook runs without errors, as GitHub does on each change:

```sh
pip install nbclient ipykernel
python notebooks/run_notebooks.py
```

## Citing

Use the "Cite this repository" button on GitHub ([CITATION.cff](CITATION.cff)), or:

```bibtex
@book{shah2026foundations,
  author = {Shah, Nihar},
  title  = {Foundations of Quantum Computing: Theory and Implementation},
  year   = {2026},
  url    = {https://github.com/Nihar-Shah2001/Quantum_Computing_Notes},
  note   = {Licensed under CC BY-NC-SA 4.0}
}
```

## License

- **Book text and figures** (`book/`): [CC BY-NC-SA 4.0](LICENSE-TEXT). Commercial use requires the author's
  prior permission; please get in touch to request it.
- **Code** (`notebooks/`): [MIT](LICENSE-CODE)

© 2024–2026 Nihar Shah
