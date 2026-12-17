# Python interview starter

No third-party packages or virtual environment are needed. Use your existing
global Python interpreter: open this folder in VS Code, run **Python: Select
Interpreter**, and choose the global interpreter you normally use. The Python
and Python Debugger extensions are needed for VS Code debugging and test
discovery.

## Run the example

```bash
python3 main.py
```

## Run tests

```bash
python3 -m unittest discover -s tests -v
```

Solved examples are in `solved/`. Run an example directly, for example:

```bash
python3 solved/hit_counter.py
python3 solved/topological_sort.py
```

Their tests are in `tests/test_hit_counter.py` and
`tests/test_topological_sort.py`.

## Debug in VS Code

- Open `main.py`, set a breakpoint, then press `F5` and choose **Debug current file**.
- To debug the tests, choose **Debug tests** from the Run and Debug panel.
- To run or debug a test from the Test Explorer, use the Testing panel.

`main.py` contains a course-scheduling example. Its tests are in
`tests/test_main.py`; tests for the solved examples are in their matching
`tests/test_*.py` files.
