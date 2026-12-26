# Software development with Python

Work through the [typing and testing notebook](17.1-TypingAndTesting.ipynb) and the [CLI notebook](17.2-CommandLine.ipynb). Then open the [expense tracker](../18-Expense%20Tracker) as a complete package example.

## Environments and dependencies

Use a virtual environment per project. `python -m pip` installs into the Python environment that runs the command. Third-party packages are installed separately from the standard library. In `pyproject.toml`, declare runtime dependencies under `[project]` and optional groups under `[project.optional-dependencies]` when appropriate. For an application you deploy, record a resolved dependency set in the format supported by your packaging workflow so another environment can reproduce it.

## Packaging

The tracker's `pyproject.toml` names its build backend, supported Python versions, Python module, and command-line entry point. Run these commands from the project directory in an active virtual environment.

```text
python -m pip install -e .
python -m unittest discover -v
python -m pip wheel --no-deps . --wheel-dir dist
```

An editable installation uses the source tree so code edits take effect without reinstalling. A wheel is a built artifact you can install in another compatible environment. To check it, install the wheel in a fresh environment and invoke the command outside the source directory.

## Quality checks

Name functions for what they do and keep their inputs and outputs clear. Put I/O at the edges so core logic can be tested with ordinary Python values. Use `python -m unittest discover -v` during development. If your project uses a formatter, linter, or type checker, run those checks with the same configuration in development and CI. Useful first checks include `python -m compileall your_package` for syntax and `python -m mypy your_package` for annotated interfaces after installing mypy.
