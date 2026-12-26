# Python Notes

Learn to read, write, test, and ship Python programs. Start with the numbered core notebooks, then build the expense tracker and choose a specialization.

## Set up

Install Python 3.11 or newer. From the repository root, create a virtual environment. Run the line for your shell to activate it.

```text
python -m venv .venv
```

```powershell
.\.venv\Scripts\Activate.ps1
```

```bash
source .venv/bin/activate
```

If PowerShell blocks activation, invoke `.\.venv\Scripts\python.exe` directly anywhere the instructions use `python`.

```text
python -m pip install jupyterlab
python -m jupyterlab
```

Windows also provides the `py` launcher on many installations. On systems where Python is available as `python3`, use that command to create the environment.

Open a notebook from JupyterLab's file browser. Select the environment's Python kernel, then run the cells from top to bottom. Restart the kernel and run all cells when checking your work. The notebooks that read local sample files expect the working directory to be the notebook's folder.

To run a script from a terminal, use `python path/to/script.py`. To experiment in the Python prompt, run `python` by itself. Notebook cells, scripts, and the prompt all execute Python, but they keep state in different ways.

## Core path

| Stage | Lessons | What to practice |
| --- | --- | --- |
| 1 | [Python basics](1-Python%20Basics) | Run code, use names and types, format strings, and do arithmetic. |
| 2 | [Control flow](2-Control%20Flow) | Trace conditions and loops, including boundary cases. |
| 3 | [Data structures](3-Data%20Structures) | Choose collections, combine them, and reason about mutation and copying. |
| 4 | [Functions](4-Functions) | Break a problem into functions and specify arguments and return values. |
| 5 | [Modules and the standard library](5-Modules) | Import your own code and use built-in tools. |
| 6?7 | [File handling](6-File%20Handling), [exceptions](7-Exception%20Handling) | Read and write local data, validate inputs, and debug tracebacks. |
| 8 | [Classes and objects](8-Class%20And%20Objects) | Model state and behavior with classes, dataclasses, and composition. |
| 9 | [Advanced language features](9-Advance%20Python%20Concepts) | Stream data with generators, wrap functions with decorators, and manage resources. |
| 10?11 | [SQLite](11-Working%20With%20Databases), [logging](12-Logging%20In%20Python) | Persist data with transactions and record application events. |
| 12 | [Software development](17-Software%20Development) | Add types, tests, a command-line interface, and package metadata. |

Predict each worked example's output before running it. When you finish a stage, change an input, test a boundary, and explain the result in your own words. The [practice guide](PRACTICE.md) includes checkpoints, hints, and worked answers.

## Project

Build a command-line expense tracker with SQLite, input validation, automated tests, and installable packaging. The [project brief and reference implementation](18-Expense%20Tracker) include commands you can run against your own database.

## Specializations

Install the dependencies for the area you want to study into the same virtual environment. The core path beyond the notebook interface uses the standard library.

| Area | Lessons | Install |
| --- | --- | --- |
| Data analysis | [NumPy, pandas, Matplotlib, and Seaborn](10-Data%20Analysis%20With%20Python) | `python -m pip install numpy pandas matplotlib seaborn openpyxl lxml` |
| Web and APIs | [Flask](13-Flask) | `python -m pip install flask` |
| Interactive data apps | [Streamlit](14-Streamlit) | `python -m pip install streamlit pandas numpy scikit-learn` |
| Performance | [Memory](15-Memory%20Management), [concurrency](16-Multithreading%20and%20Multiprocessing) | Standard library for the notebooks and process/thread demos. The optional network example needs `requests` and `beautifulsoup4`. |

Dependency versions available for a brand-new Python release may lag behind Python itself. Use a Python version supported by the libraries for your chosen track.
