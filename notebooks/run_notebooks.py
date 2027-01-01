"""Run the companion notebooks and fail if any cell raises an error.

    pip install -r notebooks/requirements.txt nbclient ipykernel
    python notebooks/run_notebooks.py                 # every notebook
    python notebooks/run_notebooks.py notebooks/ch10_simon.ipynb

No IBM Quantum account is needed: QiskitRuntimeService is replaced by a stand-in
whose least_busy() returns a simulated device. The notebook files are not changed.
A cell that is meant to fail can carry the tag "raises-exception".
"""

import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError

HERE = Path(__file__).resolve().parent
TIMEOUT = 600  # seconds per cell

FAKE_IBM_SERVICE = """
import qiskit_ibm_runtime
from qiskit_ibm_runtime.fake_provider import FakeSherbrooke

class _FakeService:
    def __init__(self, channel=None, **kwargs):
        assert channel == "ibm_quantum_platform", f"outdated channel: {channel}"

    def least_busy(self, **kwargs):
        return FakeSherbrooke()

qiskit_ibm_runtime.QiskitRuntimeService = _FakeService
"""


def run(path):
    notebook = nbformat.read(path, as_version=4)
    notebook.cells.insert(0, nbformat.v4.new_code_cell(FAKE_IBM_SERVICE))
    client = NotebookClient(
        notebook,
        timeout=TIMEOUT,
        kernel_name="python3",
        # ch15 imports ch14, so run from inside notebooks/
        resources={"metadata": {"path": str(path.parent)}},
    )
    start = time.time()
    error = None
    try:
        client.execute()
    except CellExecutionError as exc:
        error = str(exc)
    except Exception as exc:  # timeout, dead kernel, ...
        error = f"{type(exc).__name__}: {exc}"
    print(f"{'FAIL' if error else 'ok  '} {path.name} ({time.time() - start:.0f}s)", flush=True)
    return path.name, error


def main():
    paths = [Path(arg).resolve() for arg in sys.argv[1:]] or sorted(HERE.glob("*.ipynb"))
    with ThreadPoolExecutor(max_workers=2) as pool:
        failures = [(name, error) for name, error in pool.map(run, paths) if error]
    for name, error in failures:
        print(f"\n===== {name} =====\n{error}")
    print(f"\n{len(paths) - len(failures)} of {len(paths)} notebooks ran without errors")
    return 1 if failures or not paths else 0


if __name__ == "__main__":
    sys.exit(main())
