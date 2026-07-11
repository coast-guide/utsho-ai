# setuptools needs the C/C++ extension declared here (it can't go fully in
# pyproject.toml). Project metadata (name, version) lives in pyproject.toml;
# this file only describes WHAT to compile.
from setuptools import Extension, setup

setup(
    ext_modules=[
        Extension(
            name="hello",              # -> import hello  (must match PyInit_hello)
            sources=["hello.cpp"],
            extra_compile_args=["-O3", "-std=c++17"],
        )
    ],
)
