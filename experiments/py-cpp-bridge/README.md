# py-cpp-bridge

A hand-written CPython extension: **Python calling compiled C++**, with nothing hidden.
Built to understand the mechanism behind "PyTorch/numpy are used from Python but are
really compiled C++/CUDA." One module (`hello`), four functions, built up from the
smallest possible example to the buffer-protocol trick that makes numpy fast.

> New here or forgot it all? Open **[walkthrough.html](./walkthrough.html)** in a browser — a
> self-contained, interactive, from-scratch explanation of every line and concept, with the
> *why* behind each (and a live benchmark).

## Requirements

- A C++ compiler (`g++`)
- The project's Python venv at `../../.venv` (Python 3.12 with headers)

## Quickstart — build the extension and run the benchmark

From this directory:

```bash
# derive the include path + platform tag from the interpreter we'll import from
PYINC=$(../../.venv/bin/python -c "import sysconfig; print(sysconfig.get_path('include'))")
SUFFIX=$(../../.venv/bin/python -c "import sysconfig; print(sysconfig.get_config_var('EXT_SUFFIX'))")

# compile hello.cpp -> hello.<tag>.so  (a shared library Python can import)
g++ -O3 -shared -fPIC -std=c++17 -I"$PYINC" hello.cpp -o hello$SUFFIX

# run the four-tier speed comparison
../../.venv/bin/python bench.py
```

## Ship it — build a real wheel and install it

```bash
uv build --wheel                                              # -> dist/hello-0.1.0-<tags>.whl
uv pip install --python ../../.venv/bin/python dist/hello-0.1.0-*.whl

# now importable from ANY directory, no local .so needed:
cd ~ && "$OLDPWD/../../.venv/bin/python" -c "import hello; print(hello.answer())"
```

## Files

| file | what it is |
|---|---|
| `hello.cpp` | the extension source — `answer`, `add`, `dot`, `dot_buffer` |
| `bench.py` | four-tier benchmark (pure Python → C++ lists → C++ raw buffers → numpy) |
| `setup.py` | declares the C++ extension to compile (the "shipped" build) |
| `pyproject.toml` | package metadata + build backend |
| `walkthrough.html` | the full from-scratch explanation, interactive (open in a browser) |

## Example result (RTX 5060 laptop, i7-13650HX)

```
dot product of two 5,000,000-element vectors
  pure Python (boxed objects)          90.32 ms    1.0x
  C++ dot() over Python lists          15.18 ms    5.9x   compiled the loop
  C++ dot_buffer() over raw doubles     2.99 ms   30.2x   deleted the per-element unbox
  numpy.dot (BLAS reference)            1.55 ms   58.2x   hand-tuned kernel
```

Same result every tier; the speed is entirely about *how the data is stored and who runs
the loop*. That's the whole lesson. See WALKTHROUGH.md for why.

## The production path (what real projects use instead of raw C-API)

Same mechanism underneath, with the boilerplate automated:
- **nanobind** / **pybind11** — write bindings in a few lines instead of C-API by hand.
- **CMake** + **scikit-build-core** — let `pyproject.toml` / `uv` drive a CMake build of the
  extension. The 2026 standard for shipping compiled code inside a Python package.
