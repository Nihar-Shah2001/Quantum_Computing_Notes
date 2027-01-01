# Contributing

Corrections and suggestions are welcome, however small.

## Reporting a mistake

Open an [issue](https://github.com/Nihar-Shah2001/Quantum_Computing_Notes/issues) with the chapter and the
section or equation number (page numbers change between versions), what is wrong, and the correction if you know it.

## Sending a fix

Please open an issue first for anything larger than a typo or a small correction.

**Book:** edit the chapter in `book/chapters/`, then build it and check for warnings:

```sh
cd book
latexmk -pdf main.tex
python3 check_warnings.py
```

Draw circuits with quantikz rather than adding images. Only add figures you made yourself or are allowed to
redistribute, and cite sources through `book/references.bib`.

**Notebooks:** check that they still run from start to finish (no IBM Quantum account is needed):

```sh
pip install -r notebooks/requirements.txt nbclient ipykernel
python notebooks/run_notebooks.py
```

GitHub runs the same checks on pull requests.

## License of contributions

Contributions are accepted under the license of the part they change: CC BY-NC-SA 4.0 for the book and MIT for
the notebooks.
